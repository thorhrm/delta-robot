#Camera input and ball detection
import cv2
import numpy as np
import os
from copy import deepcopy
import time

gospeed = 1000
camera = None

integral = 0
prev_error = 0
previous_time = time.time()

minCircularity = 79
maxCircularity = 82

blobparams = cv2.SimpleBlobDetector_Params()

blobparams.filterByArea = True
blobparams.minArea = 150
blobparams.maxArea = 100000

blobparams.filterByCircularity = True

blobparams.filterByInertia = False

blobparams.filterByConvexity = False

blobparams.minDistBetweenBlobs = 50

def update_minCircularity(new):
    global minCircularity
    minCircularity = new / 100
    blobparams.minCircularity = minCircularity
def update_maxCircularity(new):
    global maxCircularity
    maxCircularity = new / 100
    blobparams.maxCircularity = maxCircularity

def init_camera():
    global camera

    camera = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)
    camera.set(cv2.CAP_PROP_AUTO_EXPOSURE, 1)
    camera.set(cv2.CAP_PROP_AUTO_WB, 0)
    camera.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc("M", "J", "P", "G"))
    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 360)
    camera.set(cv2.CAP_PROP_BUFFERSIZE, 1)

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

def main():
    prev_frame_time = time.time()
    new_frame_time = 0

    WIN_NAME = "Original"
    cv2.namedWindow(WIN_NAME)

    cv2.createTrackbar("minCirc", WIN_NAME, int(minCircularity), 100, update_minCircularity)
    cv2.createTrackbar("maxCirc", WIN_NAME, int(maxCircularity), 100, update_maxCircularity)
    
    global Hmin, Smin, Vmin, Hmax, Smax, Vmax, exposure, WB
    file_path = "threshold_values.txt"

    Hmin, Smin, Vmin, Hmax, Smax, Vmax, exposure, WB = get_values_from_file(file_path)


    try:
        while True:
            
            # start frame displaying time
            new_frame_time = time.time()
            new_frame_time_display = time.time()
            fps = 1/(new_frame_time - prev_frame_time)
            prev_frame_time = new_frame_time
            fps = int(fps)
            # make it into str to be able to display it as text
            fps = str(fps)
        
            ret, frame = camera.read()
            # convert BGR to HSV
            hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

            # Colour detection limits
            lower_limits = np.array([Hmin, Smin, Vmin])
            upper_limits = np.array([Hmax, Smax, Vmax])

            # Our operations on the frame come here
            thresholded = cv2.inRange(hsv_frame, lower_limits, upper_limits)

            img_reversed = cv2.bitwise_not(thresholded)
            img_reversed = cv2.rectangle(img_reversed, (0, 0), (1280-1, 720-1), (255, 255, 255), 2)

            detector = cv2.SimpleBlobDetector_create(blobparams)
        
            keypoints = detector.detect(img_reversed)

            img_fps = cv2.putText(deepcopy(frame), fps, (5, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            img_fps = cv2.drawKeypoints(img_fps, keypoints, None, (0,255,0), cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
            
            if keypoints:
                for kp in keypoints:
                    # put each coordinates seperately on img
                    x_coord = int(kp.pt[0])
                    y_coord = int(kp.pt[1])
                    
                    cv2.putText(img_fps, f"{x_coord},{y_coord}", (x_coord - 50, y_coord - 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 1)            

            cv2.imshow(WIN_NAME, img_fps)
            cv2.imshow("Thresholded", thresholded)
        
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    except KeyboardInterrupt:
        print("KeyboardInterrupt: closing program.")

    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    init_camera()
    main()

