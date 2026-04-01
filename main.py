import cv2, time
from blink_detector import BlinkDetector
from actions import scroll_down, exit_instagram

detector = BlinkDetector()

print("[INFO] Focus your browser on Instagram, then switch back here. "
      "Move the mouse to any screen corner to kill the script.\n")

try:
    while True:
        frame = detector.read_frame()
        if frame is None:
            break

        state = detector.process(frame)

        if state == "blink":
            print("Blink detected → scrolling ↓")
            scroll_down()
        elif state == "long":
            print("Eyes closed for 5s → exiting Instagram")
            exit_instagram()
            break



        cv2.imshow("BlinkControl (ESC to quit)", frame)
        if cv2.waitKey(1) & 0xFF == 27:   # ESC
            break
finally:
    detector.release()
    cv2.destroyAllWindows()
