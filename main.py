
import cv2
import mediapipe as mp
import numpy as np
import time
from collections import deque

# ==========================================
# ADVANCED EYE BLINK DETECTION SYSTEM
# ==========================================

# Initialize MediaPipe
mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)

# Eye Landmark Points
LEFT_EYE = [362, 385, 387, 263, 373, 380]
RIGHT_EYE = [33, 160, 158, 133, 153, 144]

# Detection Settings
EAR_THRESHOLD = 0.23
CONSECUTIVE_FRAMES = 2

# Drowsiness Settings
DROWSY_DURATION = 2.0

# Variables
blink_count = 0
closed_frames = 0

eye_closed_start = None
total_closed_time = 0

eye_status = "NO FACE"
drowsiness_status = "NORMAL"

# FPS Variables
prev_time = 0
fps = 0

# EAR History
ear_history = deque(maxlen=30)

# ==========================================
# EAR CALCULATION
# ==========================================

def calculate_ear(eye_points):

    vertical_1 = np.linalg.norm(
        eye_points[1] - eye_points[5]
    )

    vertical_2 = np.linalg.norm(
        eye_points[2] - eye_points[4]
    )

    horizontal = np.linalg.norm(
        eye_points[0] - eye_points[3]
    )

    if horizontal == 0:
        return 0

    ear = (
        vertical_1 + vertical_2
    ) / (2.0 * horizontal)

    return ear


# ==========================================
# DRAW EYE LANDMARKS
# ==========================================

def draw_eye_points(frame, points, color):

    for point in points:

        cv2.circle(
            frame,
            tuple(point),
            3,
            color,
            -1
        )


# ==========================================
# START WEBCAM
# ==========================================

cap = cv2.VideoCapture(0)

if not cap.isOpened():

    print("Webcam not detected!")
    exit()

print("Advanced Eye Blink Detection Started!")
print("Press Q to Exit")


# ==========================================
# MAIN LOOP
# ==========================================

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    height, width, _ = frame.shape

    # Calculate FPS
    current_time = time.time()

    if prev_time != 0:

        fps = 1 / max(
            current_time - prev_time, 0.000001
        )

    prev_time = current_time

    # Convert BGR to RGB
    rgb_frame = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    # Face Detection
    results = face_mesh.process(rgb_frame)

    eye_status = "NO FACE"
    drowsiness_status = "NORMAL"

    left_ear = 0
    right_ear = 0
    avg_ear = 0

    closed_duration = 0

    # ======================================
    # FACE LANDMARK PROCESSING
    # ======================================

    if results.multi_face_landmarks:

        for face_landmarks in results.multi_face_landmarks:

            landmarks = face_landmarks.landmark

            # Left Eye Coordinates
            left_eye_points = np.array([
                [
                    int(landmarks[i].x * width),
                    int(landmarks[i].y * height)
                ]
                for i in LEFT_EYE
            ])

            # Right Eye Coordinates
            right_eye_points = np.array([
                [
                    int(landmarks[i].x * width),
                    int(landmarks[i].y * height)
                ]
                for i in RIGHT_EYE
            ])

            # Calculate EAR
            left_ear = calculate_ear(
                left_eye_points
            )

            right_ear = calculate_ear(
                right_eye_points
            )

            avg_ear = (
                left_ear + right_ear
            ) / 2.0

            ear_history.append(avg_ear)

            # ==================================
            # BLINK DETECTION
            # ==================================

            if avg_ear < EAR_THRESHOLD:

                closed_frames += 1

                eye_status = "CLOSED"

                if eye_closed_start is None:

                    eye_closed_start = time.time()

                closed_duration = (
                    time.time() - eye_closed_start
                )

            else:

                if closed_frames >= CONSECUTIVE_FRAMES:

                    blink_count += 1

                if eye_closed_start is not None:

                    total_closed_time += (
                        time.time() - eye_closed_start
                    )

                closed_frames = 0
                eye_closed_start = None

                eye_status = "OPEN"

            # ==================================
            # DROWSINESS DETECTION
            # ==================================

            if closed_duration >= DROWSY_DURATION:

                drowsiness_status = "DROWSY"

            else:

                drowsiness_status = "NORMAL"

            # ==================================
            # DRAW LANDMARKS
            # ==================================

            landmark_color = (
                (0, 0, 255)
                if eye_status == "CLOSED"
                else (0, 255, 0)
            )

            draw_eye_points(
                frame,
                left_eye_points,
                landmark_color
            )

            draw_eye_points(
                frame,
                right_eye_points,
                landmark_color
            )

    else:

        # Reset temporary eye state when face disappears
        closed_frames = 0
        eye_closed_start = None

    # ==========================================
    # DASHBOARD DISPLAY
    # ==========================================

    cv2.rectangle(
        frame,
        (10, 10),
        (430, 300),
        (25, 25, 25),
        -1
    )

    # Title
    cv2.putText(
        frame,
        "ADVANCED EYE MONITORING",
        (25, 42),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 255),
        2
    )

    # Eye Status
    cv2.putText(
        frame,
        f"Eye Status: {eye_status}",
        (25, 85),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 0) if eye_status == "OPEN"
        else (0, 0, 255),
        2
    )

    # Blink Count
    cv2.putText(
        frame,
        f"Blink Count: {blink_count}",
        (25, 120),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    # EAR Values
    cv2.putText(
        frame,
        f"Left EAR: {left_ear:.3f}",
        (25, 155),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (255, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"Right EAR: {right_ear:.3f}",
        (25, 185),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (255, 255, 255),
        2
    )

    # FPS
    cv2.putText(
        frame,
        f"FPS: {fps:.1f}",
        (25, 220),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 0),
        2
    )

    # Drowsiness Status
    warning_color = (
        (0, 0, 255)
        if drowsiness_status == "DROWSY"
        else (0, 255, 0)
    )

    cv2.putText(
        frame,
        f"Status: {drowsiness_status}",
        (25, 255),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        warning_color,
        2
    )

    # Warning
    if drowsiness_status == "DROWSY":

        cv2.putText(
            frame,
            "WARNING! EYES CLOSED TOO LONG!",
            (25, 285),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0, 0, 255),
            2
        )

    # ==========================================
    # DISPLAY
    # ==========================================

    cv2.imshow(
        "Advanced Eye Blink Detection",
        frame
    )

    # Exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


# ==========================================
# RELEASE RESOURCES
# ==========================================

cap.release()

cv2.destroyAllWindows()

face_mesh.close()

print("\n========== SESSION SUMMARY ==========")

print("Total Blinks:", blink_count)

print(
    "Total Eye Closed Time:",
    round(total_closed_time, 2),
    "seconds"
)

print("Detection Stopped!")
