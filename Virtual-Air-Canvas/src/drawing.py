from datetime import datetime
from pathlib import Path
import cv2
import numpy as np

class AirCanvas:
    COLORS = [
        (190, 120, 255),  # Purple in BGR
        (255, 220, 80),   # Cyan
        (80, 220, 120),   # Green
        (70, 70, 255),    # Red
        (245, 245, 245)   # White
    ]

    def __init__(self, brush_size=8):
        self.brush_size = brush_size
        self.color_index = 0
        self.canvas = None
        self.previous_point = None
        self.output_dir = Path("output")
        self.output_dir.mkdir(exist_ok=True)

    def _initialize(self, frame):
        height, width = frame.shape[:2]
        if self.canvas is None or self.canvas.shape[:2] != (height, width):
            self.canvas = np.zeros((height, width, 3), dtype=np.uint8)
            self.previous_point = None

    def update(self, point, is_drawing):
        if not is_drawing or point is None:
            self.previous_point = None
            return
        if self.canvas is None:
            return
        color = self.COLORS[self.color_index]
        if self.previous_point is not None:
            cv2.line(self.canvas, self.previous_point, point, color,
                     self.brush_size, lineType=cv2.LINE_AA)
        cv2.circle(self.canvas, point, max(2, self.brush_size // 2),
                   color, -1, lineType=cv2.LINE_AA)
        self.previous_point = point

    def render(self, frame):
        self._initialize(frame)
        output = cv2.addWeighted(frame, 1.0, self.canvas, 0.85, 0)
        cv2.rectangle(output, (10, 10), (365, 92), (18, 24, 38), -1)
        cv2.putText(output, "VIRTUAL AIR CANVAS", (22, 39),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (245, 245, 245), 2)
        cv2.putText(output, "Index finger draws | C clear | S save",
                    (22, 68), cv2.FONT_HERSHEY_SIMPLEX, 0.43, (205, 215, 230), 1)
        return output

    def clear(self):
        if self.canvas is not None:
            self.canvas[:] = 0
        self.previous_point = None

    def set_color(self, index):
        if 0 <= index < len(self.COLORS):
            self.color_index = index
        self.previous_point = None

    def change_brush(self, amount):
        self.brush_size = max(2, min(40, self.brush_size + amount))

    def save(self):
        if self.canvas is None:
            raise RuntimeError("Canvas is not initialized yet.")
        path = self.output_dir / f"air_canvas_{datetime.now():%Y%m%d_%H%M%S}.png"
        if not cv2.imwrite(str(path), self.canvas):
            raise OSError("Could not save drawing.")
        return path
