import cv2
import numpy as np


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
# SECTION 2: OPEN THE PC CAMERA
# ==========================================

# 0 usually refers to the default webcam.
# If you have multiple cameras, try 1 or 2.

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("ERROR: Could not open the camera.")
    exit()


# ==========================================
# SECTION 3: REAL-TIME DETECTION
# ==========================================

while True:

    # Capture one frame from the camera.
    ret, frame = cap.read()

    if not ret:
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


# ==========================================
# SECTION 5: RELEASE RESOURCES
# ==========================================

cap.release()
cv2.destroyAllWindows()
