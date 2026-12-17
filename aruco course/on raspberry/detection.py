import time
import cv2
import numpy as np
from picamera2 import Picamera2




# ==========================================
# SECTION 1: INITIALIZE THE ARUCO DICTIONARY
# ==========================================


# Our markers belong to the 4x4 family.
# The 50 means that this dictionary contains 50 possible IDs:
# 0, 1, 2, ..., 49.


aruco_dict = cv2.aruco.getPredefinedDictionary(
   cv2.aruco.DICT_4X4_50
)


# Detector parameters control how OpenCV searches for markers.
parameters = cv2.aruco.DetectorParameters()


# Create the detector using our dictionary and parameters.
detector = cv2.aruco.ArucoDetector(
   aruco_dict,
   parameters
)




# ==========================================
# SECTION 2: OPEN THE RASPBERRY PI CAMERA
# ==========================================


picam2 = Picamera2()


try:
   config = picam2.create_preview_configuration(
       main={"format": "RGB888", "size": (640, 480)}
   )
   picam2.configure(config)
   picam2.start()
   time.sleep(0.5)  # Brief warm-up for auto-exposure / gain
except Exception as e:
   print(f"ERROR: Could not start Picamera2: {e}")
   exit()




# ==========================================
# SECTION 3: REAL-TIME DETECTION
# ==========================================


try:
   while True:


       # Capture one frame from Picamera2 as a NumPy array.
       frame = picam2.capture_array()


       if frame is None or frame.size == 0:
           print("Could not read camera frame.")
           break


       # Convert the image to grayscale.
       # ArUco detection primarily uses black and white patterns.
       gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)


       # Detect markers.
       # corners: coordinates of the four corners of each marker.
       # ids: IDs of the detected markers.
       corners, ids, rejected = detector.detectMarkers(gray_frame)


       # ==========================================
       # SECTION 4: DISPLAY DETECTED INFORMATION
       # ==========================================


       if ids is not None:


           # Draw a border around every detected marker.
           cv2.aruco.drawDetectedMarkers(frame, corners, ids)


           # Print all detected IDs.
           print("Detected IDs:", ids.flatten())


           # Process each detected marker.
           for i, marker_id in enumerate(ids.flatten()):


               print("Marker ID:", marker_id)


               # Get the four corners of this marker.
               marker_corners = corners[i][0]


               print("Corner coordinates:")
               print(marker_corners)


       else:
           print("No marker detected.")


       # Display the camera image.
       cv2.imshow("ArUco Detection", frame)


       # Press Q to quit.
       if cv2.waitKey(1) & 0xFF == ord('q'):
           break


finally:
   # ==========================================
   # SECTION 5: RELEASE RESOURCES
   # ==========================================


   picam2.stop()
   cv2.destroyAllWindows()

