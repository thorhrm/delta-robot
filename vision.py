#Camera input and ball detection
import cv2
import numpy as np
import os
from copy import deepcopy
import time

gospeed = 1000
camera = None

PLATE_WIDTH = 600
PLATE_HEIGHT = 600

corners = []
perspective_matrix = None

integral = 0
prev_error = 0
previous_time = time.time()

minCircularity = 5
maxCircularity = 100

blobparams = cv2.SimpleBlobDetector_Params()

blobparams.filterByArea = True
blobparams.minArea = 50
blobparams.maxArea = 100000

blobparams.filterByCircularity = True

blobparams.filterByInertia = False

blobparams.filterByConvexity = False

blobparams.minDistBetweenBlobs = 50

detector = cv2.SimpleBlobDetector_create(blobparams)


def update_minCircularity(new):
    global minCircularity
    minCircularity = new / 100
    blobparams.minCircularity = minCircularity
    detector = cv2.SimpleBlobDetector_create(blobparams)

def update_maxCircularity(new):
    global maxCircularity
    maxCircularity = new / 100
    blobparams.maxCircularity = maxCircularity
    detector = cv2.SimpleBlobDetector_create(blobparams)

"""
Võimaldab valida kaamerapildilt neli plaadi nurka ning arvutab
nende põhjal perspektiivimaatriksi pealtvaate koordinaatide leidmiseks.
"""
def select_corner(event, x, y, flags, param):
    global perspective_matrix
    
    if event == cv2.EVENT_LBUTTONDOWN and len(corners) < 4:
        corners.append([x, y])
        
        print(f"Nurk {len(corners)}: ({x}, {y})")
        
        if len(corners) == 4:
            src_points = np.float32(corners)
            
            dst_points = np.float32([[0,0], [PLATE_WIDTH, 0], [PLATE_WIDTH, PLATE_HEIGHT], [0, PLATE_HEIGHT]])
            
            perspective_matrix = cv2.getPerspectiveTransform(src_points, dst_points)
            
            print("Kalibreerimine valmis!")


def get_values_from_file(file_path):
    """
    This function reads the trackbar values from the text file if it exists,
    otherwise uses some default values. Finally it returns the values.
    """
    if os.path.isfile(file_path):

        with open(file_path, "r", encoding="UTF-8") as file:
            trackbar_values_dict = {}
            text = file.read().strip("{}")
                
            for row in text.split(","):
                key, val = row.split(":")
                key = key.strip().strip("'\"")
                trackbar_values_dict[key] = int(val)
        
        Hmin = trackbar_values_dict["Hminimum"]
        Smin = trackbar_values_dict["Sminimum"]
        Vmin = trackbar_values_dict["Vminimum"]
        Hmax = trackbar_values_dict["Hmaximum"]
        Smax = trackbar_values_dict["Smaximum"]
        Vmax = trackbar_values_dict["Vmaximum"]
        exposure = trackbar_values_dict["Exposure"]
        WB = trackbar_values_dict["WhiteB"]
                
    else:
        Hmin = 0
        Smin = 0
        Vmin = 0
        Hmax = 179
        Smax = 255
        Vmax = 255
        exposure = 300
        WB = 4000
    
    return Hmin, Smin, Vmin, Hmax, Smax, Vmax, exposure, WB


def init_camera(exposure, WB):
    global camera

    camera = cv2.VideoCapture(0, cv2.CAP_V4L2)
    camera.set(cv2.CAP_PROP_AUTO_EXPOSURE, 1)
    camera.set(cv2.CAP_PROP_AUTO_WB, 0)
    camera.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc("M", "J", "P", "G"))
    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 320)
    camera.set(cv2.CAP_PROP_BUFFERSIZE, 1)
    camera.set(cv2.CAP_PROP_EXPOSURE, exposure)
    camera.set(cv2.CAP_PROP_WB_TEMPERATURE, WB)

    return camera

""" Paneb kaamerale parameetrid paika ja kaamera tööle"""
def init_vision():
    prev_frame_time = time.time()
    new_frame_time = 0

    WIN_NAME = "Original"
    cv2.namedWindow(WIN_NAME)
    
    cv2.setMouseCallback(WIN_NAME, select_corner)

    cv2.createTrackbar("minCirc", WIN_NAME, int(minCircularity), 100, update_minCircularity)
    cv2.createTrackbar("maxCirc", WIN_NAME, int(maxCircularity), 100, update_maxCircularity)
    
    global Hmin, Smin, Vmin, Hmax, Smax, Vmax, exposure, WB
    file_path = "threshold_values.txt"

    Hmin, Smin, Vmin, Hmax, Smax, Vmax, exposure, WB = get_values_from_file(file_path)
    init_camera(exposure, WB)

    return camera, WIN_NAME, prev_frame_time

""" Vajadusel saab fps'i arvutama panna"""

def get_fps(prev_frame_time):
    # start frame displaying time
    new_frame_time = time.time()
    new_frame_time_display = time.time()
    fps = 1/(new_frame_time - prev_frame_time)
    prev_frame_time = new_frame_time
    fps = int(fps)
    # make it into str to be able to display it as text
    fps = str(fps)

    return fps, prev_frame_time

""" Lävendab pildi ära"""
def get_thresholded_image(camera):
    ret, frame = camera.read()
    # convert BGR to HSV
    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Colour detection limits
    lower_limits = np.array([Hmin, Smin, Vmin])
    upper_limits = np.array([Hmax, Smax, Vmax])

    # Our operations on the frame come here
    thresholded = cv2.inRange(hsv_frame, lower_limits, upper_limits)

    img_reversed = cv2.bitwise_not(thresholded)
    img_reversed = cv2.rectangle(img_reversed, (0, 0), (640-1, 320-1), (255, 255, 255), 2)

    return frame, thresholded, img_reversed

""" Annab palli koordinaadid ülevalt alla vaates"""
def get_ball_coordinates(img_reversed):
    keypoints = detector.detect(img_reversed)
    coordinates = []

    if keypoints:
        for kp in keypoints:
            x_coord = int(kp.pt[0])
            y_coord = int(kp.pt[1])

            if perspective_matrix is not None:
                point = np.array([x_coord, y_coord], dtype=np.float32).reshape(1,1,2)

                corrected = cv2.perspectiveTransform(point, perspective_matrix)

                top_x, top_y = corrected[0][0]
                coordinates.append((top_x, top_y))
            else:
                coordinates.append((x_coord, y_coord))

    return coordinates, keypoints

""" manab pildid ekraanile koos palli asukohaga pealtvaates(kui on plaadi nurgad valitud) ja nurga all vaates"""
def show_images(frame, thresholded, keypoints, coordinates, fps, WIN_NAME):
    img = cv2.putText(deepcopy(frame), fps, (5, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    img = cv2.drawKeypoints(img, keypoints, None, (0,255,0), cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)

    if keypoints:
        for i, kp in enumerate(keypoints):
            # put each coordinates seperately on img
            x_coord = int(kp.pt[0])
            y_coord = int(kp.pt[1])

            cv2.putText(img, f"{x_coord},{y_coord}", (x_coord - 50, y_coord - 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 1)

            if perspective_matrix is not None:
                top_x, top_y = coordinates[i]

                cv2.putText(img, f"{top_x:.1f}, {top_y:.1f}", (int(x_coord) - 50, int(y_coord) + 35), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,255),1)

    cv2.imshow(WIN_NAME, img)
    cv2.imshow("Thresholded", thresholded)

    return cv2.waitKey(1) & 0xFF == ord("q")


def close_vision(camera):
    camera.release()
    cv2.destroyAllWindows()