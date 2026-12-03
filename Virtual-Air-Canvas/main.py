import argparse
import time
import cv2
from src.drawing import AirCanvas
from src.hand_tracking import HandTracker

def parse_args():
    parser = argparse.ArgumentParser(description="Draw in the air using hand gestures.")
    parser.add_argument("--camera", type=int, default=0, help="Webcam index")
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--height", type=int, default=720)
    return parser.parse_args()

def main():
    args = parse_args()
    camera = cv2.VideoCapture(args.camera)
    camera.set(cv2.CAP_PROP_FRAME_WIDTH, args.width)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, args.height)
    if not camera.isOpened():
        raise SystemExit(f"Cannot open camera {args.camera}. Close other camera apps or try --camera 1.")

    tracker = HandTracker()
    canvas = AirCanvas()
    previous_time = time.time()
    print("Raise your index finger to draw. Keys: 1-5 colors, +/- brush, c clear, s save, q quit.")

    try:
        while True:
            ok, frame = camera.read()
            if not ok:
                print("Could not read webcam frame.")
                break
            frame = cv2.flip(frame, 1)
            frame = cv2.resize(frame, (args.width, args.height))
            tracked = tracker.process(frame)
            if tracked:
                frame, fingertip, drawing = tracked
                canvas.update(fingertip, drawing)

            display = canvas.render(frame)
            now = time.time()
            fps = 1 / max(now - previous_time, 1e-6)
            previous_time = now
            cv2.putText(display, f"FPS: {int(fps)}", (args.width - 130, 34),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (240, 240, 240), 2)
            cv2.imshow("Virtual Air Canvas", display)

            key = cv2.waitKey(1) & 0xFF
            if key in (ord("q"), 27):
                break
            if key == ord("c"):
                canvas.clear()
            elif key == ord("s"):
                print("Saved:", canvas.save())
            elif key in (ord("+"), ord("=")):
                canvas.change_brush(2)
            elif key in (ord("-"), ord("_")):
                canvas.change_brush(-2)
            elif ord("1") <= key <= ord("5"):
                canvas.set_color(key - ord("1"))
    finally:
        tracker.close()
        camera.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
