import time
import cv2
import numpy as np
from picamera2 import Picamera2




# ==========================================
# SECTION 1: CHECKERBOARD CONFIGURATION
# ==========================================


# Number of INNER corners, not squares.
CHECKERBOARD = (9, 6)


# Physical size of one checkerboard square, in mm.
SQUARE_SIZE = 25.0


# Run checkerboard detection every N frames to keep video smooth.
DETECT_EVERY_N_FRAMES = 2


objp = np.zeros(
   (CHECKERBOARD[0] * CHECKERBOARD[1], 3),
   np.float32
)


objp[:, :2] = np.mgrid[
   0:CHECKERBOARD[0],
   0:CHECKERBOARD[1]
].T.reshape(-1, 2)


objp *= SQUARE_SIZE


object_points = []
image_points = []




# ==========================================
# SECTION 2: OPEN CAMERA (PICAMERA2)
# ==========================================


picam2 = Picamera2()


try:
   config = picam2.create_preview_configuration(
       main={"format": "XRGB8888", "size": (640, 480)}
   )
   picam2.configure(config)
   picam2.start()
   time.sleep(0.5)
except Exception as e:
   print(f"ERROR: Could not start Picamera2: {e}")
   raise SystemExit(1)


print("Show your checkerboard to the camera.")
print("Press SPACE to capture a calibration image.")
print("Press Q when you have collected enough images.")


image_size = None
frame_count = 0
last_found = False
last_refined = None




# ==========================================
# SECTION 3: COLLECT CHECKERBOARD IMAGES
# ==========================================


try:
   while True:
       rgba_frame = picam2.capture_array()


       if rgba_frame is None or rgba_frame.size == 0:
           print("Could not read camera frame.")
           break


       frame = cv2.cvtColor(rgba_frame, cv2.COLOR_BGRA2BGR)
       gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
       image_size = gray.shape[::-1]


       frame_count += 1
       display = frame.copy()


       if frame_count % DETECT_EVERY_N_FRAMES == 0:
           found, corners = cv2.findChessboardCorners(
               gray,
               CHECKERBOARD,
               cv2.CALIB_CB_FAST_CHECK
           )


           if found:
               last_refined = cv2.cornerSubPix(
                   gray,
                   corners,
                   (11, 11),
                   (-1, -1),
                   (
                       cv2.TERM_CRITERIA_EPS +
                       cv2.TERM_CRITERIA_MAX_ITER,
                       30,
                       0.001
                   )
               )
               last_found = True
           else:
               last_found = False
               last_refined = None


       if last_found and last_refined is not None:
           cv2.drawChessboardCorners(
               display,
               CHECKERBOARD,
               last_refined,
               True
           )
           cv2.putText(
               display,
               "Checkerboard detected - press SPACE",
               (20, 30),
               cv2.FONT_HERSHEY_SIMPLEX,
               0.6,
               (0, 255, 0),
               2
           )


       cv2.imshow("Camera Calibration", display)


       key = cv2.waitKey(1) & 0xFF


       if key == ord(' ') and last_found and last_refined is not None:
           object_points.append(objp.copy())
           image_points.append(last_refined.copy())
           print("Calibration images collected:", len(object_points))


       if key == ord('q'):
           break


finally:
   picam2.stop()
   picam2.close()
   cv2.destroyAllWindows()




# ==========================================
# SECTION 4: CALCULATE CAMERA PARAMETERS
# ==========================================


if len(object_points) < 10:
   raise RuntimeError(
       "Collect at least 10 different checkerboard views."
   )


ret, camera_matrix, dist_coeffs, rvecs, tvecs = cv2.calibrateCamera(
   object_points,
   image_points,
   image_size,
   None,
   None
)




# ==========================================
# SECTION 5: SAVE CALIBRATION
# ==========================================


np.savez(
   "camera_calibration.npz",
   camera_matrix=camera_matrix,
   dist_coeffs=dist_coeffs
)


print("\nCalibration completed!")
print("Reprojection RMS error:", ret)
print("Camera matrix:\n", camera_matrix)
print("Distortion coefficients:\n", dist_coeffs)
print("\nSaved to camera_calibration.npz")



