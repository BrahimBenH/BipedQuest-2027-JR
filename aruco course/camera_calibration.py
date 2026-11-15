import cv2
import numpy as np


# ==========================================
# SECTION 1: CHECKERBOARD CONFIGURATION
# ==========================================

# Number of INNER corners, not squares.
CHECKERBOARD = (9, 6)

# Physical size of one checkerboard square, in mm.
SQUARE_SIZE = 25.0

# Prepare the 3D coordinates of the checkerboard corners.
# The checkerboard is assumed to lie on the Z = 0 plane.

objp = np.zeros(
    (CHECKERBOARD[0] * CHECKERBOARD[1], 3),
    np.float32
)

objp[:, :2] = np.mgrid[
    0:CHECKERBOARD[0],
    0:CHECKERBOARD[1]
].T.reshape(-1, 2)

objp *= SQUARE_SIZE


# These arrays will contain the corresponding 3D and 2D points.
object_points = []
image_points = []


# ==========================================
# SECTION 2: OPEN CAMERA
# ==========================================

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    raise RuntimeError("Cannot open camera")

print("Show your checkerboard to the camera.")
print("Press SPACE to capture a calibration image.")
print("Press Q when you have collected enough images.")

image_size = None


# ==========================================
# SECTION 3: COLLECT CHECKERBOARD IMAGES
# ==========================================

while True:

    ret, frame = cap.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    image_size = gray.shape[::-1]

    # Detect the internal checkerboard corners.
    found, corners = cv2.findChessboardCorners(
        gray,
        CHECKERBOARD,
        None
    )

    display = frame.copy()

    if found:

        # Refine the detected corner coordinates.
        refined = cv2.cornerSubPix(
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

        cv2.drawChessboardCorners(
            display,
            CHECKERBOARD,
            refined,
            found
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

    # Save a calibration view when SPACE is pressed.
    if key == ord(' ') and found:

        object_points.append(objp.copy())
        image_points.append(refined.copy())

        print(
            "Calibration images collected:",
            len(object_points)
        )

    if key == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()


# ==========================================
# SECTION 4: CALCULATE CAMERA PARAMETERS
# ==========================================

if len(object_points) < 10:
    raise RuntimeError(
        "Collect at least 10 different checkerboard views."
    )

ret, camera_matrix, dist_coeffs, rvecs, tvecs = (
    cv2.calibrateCamera(
        object_points,
        image_points,
        image_size,
        None,
        None
    )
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