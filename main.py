import cv2
import time
import numpy as np
import HandTrackingModule as htm
import math
import ctypes
from collections import deque

################################
# Camera settings
################################
wCam, hCam = 640, 480

# Win32 key codes for volume
VK_VOLUME_MUTE = 0xAD
VK_VOLUME_DOWN = 0xAE
VK_VOLUME_UP = 0xAF

user32 = ctypes.windll.user32

def press_key(vk_code):
    """Press and release a single key via Win32."""
    user32.keybd_event(vk_code, 0, 0, 0)
    user32.keybd_event(vk_code, 0, 2, 0)

################################
# Init camera + detector
################################
cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)
pTime = 0

detector = htm.handDetector(detectionCon=0.7)

################################
# Volume control state
################################
current_steps = 25
last_volume_update = 0
update_interval = 0.1

volPer = current_steps * 2
volBar = np.interp(volPer, [0, 100], [400, 150])

################################
# Helper: choose UI color based on volume
################################
def get_volume_color(vol_percent):
    if vol_percent < 30:
        return (0, 255, 0)
    elif vol_percent < 70:
        return (0, 255, 255)
    else:
        return (0, 0, 255)

################################
# Helper: draw modern volume bar
################################
def draw_volume_bar(img, vol_percent, x=50, y_top=150, y_bottom=400, bar_width=35):
    cv2.rectangle(img, (x, y_top), (x + bar_width, y_bottom),
                  (60, 60, 60), 2, cv2.LINE_AA)
    fill_y = int(np.interp(vol_percent, [0, 100], [y_bottom, y_top]))
    color = get_volume_color(vol_percent)

    cv2.rectangle(img, (x + 3, fill_y), (x + bar_width - 3, y_bottom - 3),
                  color, -1, cv2.LINE_AA)

    cv2.circle(img, (x + bar_width // 2, fill_y), 7, color, cv2.FILLED, cv2.LINE_AA)

    cv2.putText(img, f'{int(vol_percent)} %', (x - 10, y_bottom + 40),
                cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2, cv2.LINE_AA)

################################
# Main loop
################################
while True:
    success, img = cap.read()
    if not success:
        continue

    img = detector.findHands(img)
    lmList = detector.findPosition(img, draw=True)

    if len(lmList) != 0:
        x1, y1 = lmList[4][1], lmList[4][2]
        x2, y2 = lmList[8][1], lmList[8][2]
        cx, cy = (x1 + x2) // 2, (y1 + y2) // 2

        # Distance
        length = math.hypot(x2 - x1, y2 - y1)

        # NEW sensitivity
        desired_steps = int(np.interp(length, [30, 200], [0, 50]))

        now = time.time()
        if now - last_volume_update > update_interval:
            delta = desired_steps - current_steps

            if abs(delta) >= 1:
                step_sign = 1 if delta > 0 else -1
                steps_to_send = min(abs(delta), 3)

                for _ in range(steps_to_send):
                    press_key(VK_VOLUME_UP if step_sign > 0 else VK_VOLUME_DOWN)

                current_steps += step_sign * steps_to_send
                last_volume_update = now

        volPer = max(0, min(100, current_steps * 2))

        # Neutral fingertip drawing
        cv2.circle(img, (x1, y1), 10, (255, 0, 255), cv2.FILLED)
        cv2.circle(img, (x2, y2), 10, (255, 0, 255), cv2.FILLED)
        cv2.line(img, (x1, y1), (x2, y2), (255, 0, 255), 2)
        cv2.circle(img, (cx, cy), 7, (255, 0, 255), cv2.FILLED)

    draw_volume_bar(img, volPer)

    cTime = time.time()
    fps = 1 / (cTime - pTime)
    pTime = cTime

    cv2.putText(img, f'FPS: {int(fps)}', (40, 40),
                cv2.FONT_HERSHEY_PLAIN, 1.5, (255, 255, 255), 2)

    cv2.imshow("Img", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
