#Camera input and ball detection
import cv2

def init_camera() -> cv2.VideoCapture:
    pass

def capture_frame(camera:cv2.VideoCapture) -> numpy.ndarray:
    pass

def detect_balls(frame:numpy.ndarray, detection_config) -> list:
    return [] #mmm
    #list of balls, [(x,y,radius),...]