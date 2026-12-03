import cv2
import mediapipe as mp

class HandTracker:
    def __init__(self, detection_confidence=0.65, tracking_confidence=0.60):
        self.mp_hands = mp.solutions.hands
        self.drawer = mp.solutions.drawing_utils
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            model_complexity=1,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence
        )

    @staticmethod
    def _index_is_raised(landmarks):
        # Image y-coordinates increase downward.
        return landmarks[8].y < landmarks[6].y

    def process(self, frame):
        height, width = frame.shape[:2]
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = self.hands.process(rgb)
        if not result.multi_hand_landmarks:
            return None

        hand = result.multi_hand_landmarks[0]
        self.drawer.draw_landmarks(frame, hand, self.mp_hands.HAND_CONNECTIONS)
        tip = hand.landmark[8]
        point = (
            max(0, min(width - 1, int(tip.x * width))),
            max(0, min(height - 1, int(tip.y * height)))
        )
        return frame, point, self._index_is_raised(hand.landmark)

    def close(self):
        self.hands.close()
