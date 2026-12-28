import cv2
import mediapipe as mp
import pyautogui
import time

# Model file
MODEL_PATH = "hand_landmarker.task"

# MediaPipe imports
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# Hand tracking configuration
base_options = python.BaseOptions(
    model_asset_path=MODEL_PATH
)

options = vision.HandLandmarkerOptions(
    base_options=base_options,
    num_hands=1
)

detector = vision.HandLandmarker.create_from_options(options)

# Webcam
cap = cv2.VideoCapture(0)

previous_y = None
DEADZONE = 5

print("AirScroll started")
print("Move your index finger up or down")
print("Press Q to quit")

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb
    )

    result = detector.detect(mp_image)

    status = "Hand not detected"

    if result.hand_landmarks:

        landmarks = result.hand_landmarks[0]

        index_tip = landmarks[8]
        index_pip = landmarks[6]

        middle_tip = landmarks[12]
        middle_pip = landmarks[10]

        ring_tip = landmarks[16]
        ring_pip = landmarks[14]

        pinky_tip = landmarks[20]
        pinky_pip = landmarks[18]

        index_up = index_tip.y < index_pip.y
        middle_up = middle_tip.y < middle_pip.y
        ring_up = ring_tip.y < ring_pip.y
        pinky_up = pinky_tip.y < pinky_pip.y

        open_palm = index_up and middle_up and ring_up and pinky_up

        h, w, _ = frame.shape

        x = int(index_tip.x * w)
        y = int(index_tip.y * h)

        cv2.circle(frame, (x, y), 12, (0, 255, 0), -1)

        if open_palm:

            status = "PAUSED"
            previous_y = None

        elif index_up and not middle_up and not ring_up and not pinky_up:

            if previous_y is not None:

                movement = previous_y - y

                if abs(movement) > DEADZONE:

                    scroll = int(movement * 5)


                    scroll = max(-20, min(20, scroll))
                    if scroll != 0:

                      pyautogui.scroll(scroll)

                    if movement > 0:
                        status = "Scrolling UP"
                    else:
                        status = "Scrolling DOWN"

                else:
                    status = "Finger steady"

            else:
                status = "Tracking finger"

            previous_y = y

        else:
            status = "Show index finger only"
            previous_y = None

    else:
        previous_y = None

    cv2.putText(
        frame,
        status,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.putText(
        frame,
        "AirScroll | Press Q to exit",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    cv2.imshow("AirScroll", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
detector.close()
cv2.destroyAllWindows()