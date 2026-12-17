import time
import cv2
from picamera2 import Picamera2


# ==========================================
# SECTION 1: INITIALIZE THE ARUCO DICTIONARY
# ==========================================


aruco_dict = cv2.aruco.getPredefinedDictionary(
   cv2.aruco.DICT_4X4_50
)
parameters = cv2.aruco.DetectorParameters()
detector = cv2.aruco.ArucoDetector(
   aruco_dict,
   parameters
)




# [MODIFIED] Wrapped camera setup, detection loop, and cleanup inside a callable function
# so com.py can request an ArUco ID on demand instead of running a standalone loop at import time.
def get_aruco_id(timeout=10.0, show_window=True):
   """Capture frames until an ArUco marker is found and return its ID (int), or None."""


   # [MODIFIED] Moved Picamera2 initialization inside get_aruco_id() so each call starts fresh
   # and properly releases the camera when done.
   picam2 = Picamera2()


   try:
       config = picam2.create_preview_configuration(
           main={"format": "RGB888", "size": (640, 480)}
       )
       picam2.configure(config)
       picam2.start()
       time.sleep(0.5)  # Brief warm-up for auto-exposure / gain


       # [MODIFIED] Recorded start time to enforce a detection timeout so com.py does not hang forever.
       start_time = time.monotonic()


       # ==========================================
       # SECTION 2: REAL-TIME DETECTION LOOP
       # ==========================================
       while True:
           # [MODIFIED] Added timeout check; returns None if no marker is detected in time.
           if timeout is not None and (time.monotonic() - start_time) >= timeout:
               print("Timed out waiting for an ArUco marker.")
               return None


           frame = picam2.capture_array()


           if frame is None or frame.size == 0:
               print("Could not read camera frame.")
               # [MODIFIED] Changed 'break' to 'return None' so the function exits cleanly to com.py.
               return None


           gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
           corners, ids, rejected = detector.detectMarkers(gray_frame)


           # ==========================================
           # SECTION 3: HANDLE DETECTED MARKERS & RETURN ID
           # ==========================================
           if ids is not None and len(ids) > 0:
               # [MODIFIED] Converted NumPy array of IDs to a flat list/array and cast the first ID to Python int.
               detected_ids = ids.flatten()
               marker_id = int(detected_ids[0])


               cv2.aruco.drawDetectedMarkers(frame, corners, ids)
               print("Detected IDs:", detected_ids)
               print("Returning Marker ID:", marker_id)


               # [MODIFIED] Guarded cv2.imshow behind show_window so headless/SSH runs won't crash.
               if show_window:
                   cv2.imshow("ArUco Detection", frame)
                   cv2.waitKey(300)  # Brief pause so the detected frame is visible before closing


               # [MODIFIED] Returned the detected marker_id immediately back to the caller (com.py).
               return marker_id
           else:
               print("No marker detected.")


           # [MODIFIED] Guarded GUI display and 'q' key cancellation behind show_window.
           if show_window:
               cv2.imshow("ArUco Detection", frame)


               # Press Q to cancel early and return None instead of breaking into an undefined variable.
               if cv2.waitKey(1) & 0xFF == ord('q'):
                   print("Detection cancelled by user.")
                   return None


   # [MODIFIED] Added exception handling inside the function so errors return None cleanly
   # while still running the 'finally' cleanup block.
   except Exception as e:
       print(f"ERROR during ArUco detection: {e}")
       return None


   finally:
       # ==========================================
       # SECTION 4: RELEASE RESOURCES
       # ==========================================
       picam2.stop()
       # [MODIFIED] Only destroy OpenCV windows if a window was opened.
       if show_window:
           cv2.destroyAllWindows()




# [MODIFIED] Added __main__ guard so detection.py can still be tested on its own,
# while NOT running automatically when imported by com.py.
if __name__ == "__main__":
   test_id = get_aruco_id()
   print("Standalone test returned ID:", test_id)
