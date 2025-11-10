import cv2
import mediapipe as mp
import numpy as np
import screen_brightness_control as sbc

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)

cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()
    if not success:
        break

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # Get coordinates of thumb tip and index finger tip
            h, w, c = img.shape
            landmarks = hand_landmarks.landmark
            x1, y1 = int(landmarks[4].x * w), int(landmarks[4].y * h)   # Thumb tip
            x2, y2 = int(landmarks[8].x * w), int(landmarks[8].y * h)   # Index tip

            # Draw line between them
            cv2.line(img, (x1, y1), (x2, y2), (255, 0, 0), 3)
            cv2.circle(img, (x1, y1), 8, (0, 0, 255), cv2.FILLED)
            cv2.circle(img, (x2, y2), 8, (0, 0, 255), cv2.FILLED)

            # Calculate distance
            distance = np.hypot(x2 - x1, y2 - y1)

            # Map distance (say 20–200 pixels) to brightness 0–100%
            brightness = np.interp(distance, [20, 200], [0, 100])
            sbc.set_brightness(int(brightness))

            # Show brightness on screen
            cv2.putText(img, f'Brightness: {int(brightness)}%', (50, 100),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

    cv2.imshow("Brightness Control", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
