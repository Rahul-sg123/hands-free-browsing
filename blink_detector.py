import cv2, time, numpy as np
import mediapipe as mp

# MediaPipe setup
_mp_mesh  = mp.solutions.face_mesh
_mesh     = _mp_mesh.FaceMesh(refine_landmarks=True, max_num_faces=1)
# Landmark indices for both eyes (MediaPipe FaceMesh 468-pt model)
LEFT  =  [33, 246, 161, 160, 159, 158, 157, 173]
RIGHT =  [362, 398, 384, 385, 386, 387, 388, 466]

def _ear(eye, lm, w, h):
    """Eye-Aspect-Ratio – distance formula with MediaPipe landmarks."""
    pts = [(int(lm[i].x*w), int(lm[i].y*h)) for i in eye]
    # vertical distances (v1 = p2-p6, v2 = p3-p5)
    v1 = np.linalg.norm(np.subtract(pts[1], pts[5]))
    v2 = np.linalg.norm(np.subtract(pts[2], pts[4]))
    # horizontal distance (p1-p4)
    h1 = np.linalg.norm(np.subtract(pts[0], pts[3]))
    return (v1+v2) / (2.0*h1)

class BlinkDetector:
    def __init__(self, blink_thresh=.21, long_close_sec=5):
        self.thresh   = blink_thresh      # tweak after calibration
        self.long_sec = long_close_sec
        self.closed_start = None
        self.cap   = cv2.VideoCapture(0)

    def read_frame(self):
        ok, frame = self.cap.read()
        return frame if ok else None

    def process(self, frame):
        h, w = frame.shape[:2]
        rgb  = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        res  = _mesh.process(rgb)
        if not res.multi_face_landmarks:
            self.closed_start = None
            return None       # no face

        lm  = res.multi_face_landmarks[0].landmark
        ear = (_ear(LEFT, lm, w, h) + _ear(RIGHT, lm, w, h)) / 2

        if ear < self.thresh:               # eye closed
            if self.closed_start is None:
                self.closed_start = time.time()
            return "closed"
        else:                               # eye open
            if self.closed_start:
                dur = time.time() - self.closed_start
                self.closed_start = None
                return "long" if dur >= self.long_sec else "blink"
            return None

    def release(self):
        self.cap.release()
