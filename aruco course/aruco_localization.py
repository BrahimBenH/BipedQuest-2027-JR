
import cv2
import numpy as np


# ==========================================
# SECTION 1: CONFIGURATION
# ==========================================

# Physical marker side length.
# IMPORTANT: We use millimeters everywhere.
MARKER_SIZE = 100.0

# Select the ArUco dictionary.
aruco_dict = cv2.aruco.getPredefinedDictionary(
    cv2.aruco.DICT_4X4_50
)

parameters = cv2.aruco.DetectorParameters()

detector = cv2.aruco.ArucoDetector(
    aruco_dict,
    parameters
)


# ==========================================
# SECTION 2: LOAD CAMERA CALIBRATION
# ==========================================

# Load the parameters obtained from camera_calibration.py.

calibration = np.load("camera_calibration.npz")

camera_matrix = calibration["camera_matrix"]
dist_coeffs = calibration["dist_coeffs"]

print("Camera matrix:\n", camera_matrix)


# ==========================================
# SECTION 3: DEFINE THE MARKER GEOMETRY
# ==========================================

# We define the four corners of a 100 mm square.
#
# The coordinate system is centered on the marker.
# Its Z coordinate is zero because the marker is flat.
#
# The corner order must correspond to the detected
# ArUco corner order:
# top-left, top-right, bottom-right, bottom-left.

half_size = MARKER_SIZE / 2

marker_points = np.array([
    [-half_size,  half_size, 0],
    [ half_size,  half_size, 0],
    [ half_size, -half_size, 0],
    [-half_size, -half_size, 0]
], dtype=np.float32)


# ==========================================
# SECTION 4: OPEN CAMERA
# ==========================================

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    raise RuntimeError("Cannot open camera")


# ==========================================
# SECTION 5: REAL-TIME DETECTION
# ==========================================

while True:

    ret, frame = cap.read()

    if not ret:
        break

    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    corners, ids, rejected = detector.detectMarkers(gray)

    if ids is not None:

        cv2.aruco.drawDetectedMarkers(
            frame,
            corners,
            ids
        )

        # Process each detected marker.
        for i, marker_id in enumerate(ids.flatten()):

            # Extract the four detected image corners.
            image_points = corners[i][0].astype(
                np.float32
            )

            # ==========================================
            # SECTION 6: SOLVE THE PNP PROBLEM
            # ==========================================

            success, rvec, tvec = cv2.solvePnP(
                marker_points,
                image_points,
                camera_matrix,
                dist_coeffs,
                flags=cv2.SOLVEPNP_IPPE_SQUARE
            )

            if not success:
                continue

            # tvec contains X, Y and Z in millimeters.
            X, Y, Z = tvec.flatten()

            # Calculate actual Euclidean distance.
            distance = np.linalg.norm(tvec)

            # ==========================================
            # SECTION 7: DRAW 3D COORDINATE AXES
            # ==========================================

            # Draw the marker's coordinate frame.
            cv2.drawFrameAxes(
                frame,
                camera_matrix,
                dist_coeffs,
                rvec,
                tvec,
                50
            )

            # ==========================================
            # SECTION 8: DISPLAY MEASUREMENTS
            # ==========================================

            center_x = int(
                np.mean(image_points[:, 0])
            )

            center_y = int(
                np.mean(image_points[:, 1])
            )

            # Position text above the marker.
            cv2.putText(
                frame,
                f"ID: {marker_id}",
                (center_x - 60, center_y - 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"X: {X:.1f} mm",
                (center_x - 60, center_y - 25),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (255, 0, 0),
                2
            )

            cv2.putText(
                frame,
                f"Y: {Y:.1f} mm",
                (center_x - 60, center_y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (255, 0, 0),
                2
            )

            cv2.putText(
                frame,
                f"Z: {Z:.1f} mm",
                (center_x - 60, center_y + 25),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (255, 0, 0),
                2
            )

            cv2.putText(
                frame,
                f"Distance: {distance:.1f} mm",
                (center_x - 60, center_y + 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 255, 255),
                2
            )

            # Print values in terminal.
            print(
                f"ID={marker_id} | "
                f"X={X:.2f} mm | "
                f"Y={Y:.2f} mm | "
                f"Z={Z:.2f} mm | "
                f"D={distance:.2f} mm"
            )

    cv2.imshow("ArUco 3D Localization", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


# ==========================================
# SECTION 9: CLOSE EVERYTHING
# ==========================================

cap.release()
cv2.destroyAllWindows()
