import cv2
import pyautogui
import time
import numpy as np
from cvzone.HandTrackingModule import HandDetector

pyautogui.FAILSAFE = False

SCREEN_W, SCREEN_H = pyautogui.size()

class Smoother:
    def __init__(self, size=6):
        self.buf = []
        self.size = size
    def update(self, val):
        self.buf.append(val)
        if len(self.buf) > self.size:
            self.buf.pop(0)
        return int(np.mean(self.buf))

smooth_x = Smoother(6)
smooth_y = Smoother(6)

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("[ERROR] Webcam not found.")
        return

    detector = HandDetector(detectionCon=0.8, maxHands=1)

    last_action_t = 0
    COOLDOWN = 0.6

    print("Touchless Mouse running. Press Q to quit.")
    print("  Fist        -> Move cursor")
    print("  Index up    -> Left click")
    print("  Index+Mid   -> Right click")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        cam_h, cam_w = frame.shape[:2]
        hands, frame = detector.findHands(frame, draw=True)

        gesture = "NONE"

        if hands:
            hand    = hands[0]
            fingers = detector.fingersUp(hand)
            # [Thumb, Index, Middle, Ring, Pinky]
            thumb, index, middle, ring, pinky = fingers

            lm = hand["lmList"]
            # Use palm center (landmark 9) for position — stays stable when fingers move
            hand_cx = lm[9][0]
            hand_cy = lm[9][1]

            # Map to screen
            margin = 0.15
            rel_x = (hand_cx / cam_w - margin) / (1 - 2 * margin)
            rel_y = (hand_cy / cam_h - margin) / (1 - 2 * margin)
            rel_x = max(0.0, min(1.0, rel_x))
            rel_y = max(0.0, min(1.0, rel_y))

            sx = smooth_x.update(int(rel_x * SCREEN_W))
            sy = smooth_y.update(int(rel_y * SCREEN_H))

            now = time.time()

            # Fist — move cursor
            if fingers == [0, 0, 0, 0, 0]:
                pyautogui.moveTo(sx, sy)
                gesture = "MOVE"

            # Index only — left click
            elif index and not middle and not ring and not pinky:
                pyautogui.moveTo(sx, sy)
                if now - last_action_t > COOLDOWN:
                    pyautogui.click()
                    last_action_t = now
                gesture = "LEFT CLICK"

            # Index + Middle — right click
            elif index and middle and not ring and not pinky:
                pyautogui.moveTo(sx, sy)
                if now - last_action_t > COOLDOWN:
                    pyautogui.rightClick()
                    last_action_t = now
                gesture = "RIGHT CLICK"

            else:
                # Still move cursor for any other gesture
                pyautogui.moveTo(sx, sy)
                gesture = "IDLE"

        # HUD
        h, w = frame.shape[:2]
        cv2.rectangle(frame, (0, 0), (w, 45), (20, 20, 20), -1)
        color = (0, 255, 0) if gesture == "MOVE" else \
                (0, 200, 255) if gesture == "LEFT CLICK" else \
                (0, 100, 255) if gesture == "RIGHT CLICK" else \
                (180, 180, 180)
        cv2.putText(frame, f"Action: {gesture}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)

        cv2.imshow("Touchless Mouse  |  Q to quit", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
