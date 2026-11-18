#!/usr/bin/env python3

import cv2
import numpy as np
import os


# NB! This function will be re-used in the future labs
def init_camera():
    """
    This function initializes the camera by opening it and disabling automatic
    parameter changes for exposure and white balance.
    Also, it sets the desired values for exposure and white balance.
    """
    global camera
    camera = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)
    
    camera.set(cv2.CAP_PROP_AUTO_EXPOSURE, 1)
    camera.set(cv2.CAP_PROP_AUTO_WB, 0)
    
    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 360)

    camera.set(cv2.CAP_PROP_EXPOSURE, exposure)
    camera.set(cv2.CAP_PROP_WB_TEMPERATURE, WB)


# NB! This function will be re-used in the future labs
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
        exposure = 100
        WB = 3000
    
    return Hmin, Smin, Vmin, Hmax, Smax, Vmax, exposure, WB


def write_values_to_file(file_path):
    """
    This function writes the updated trackbar values into the text file
    """
    trackbar_values = {
        "Hminimum":Hmin,
        "Sminimum":Smin,
        "Vminimum":Vmin,
        "Hmaximum":Hmax,
        "Smaximum":Smax,
        "Vmaximum":Vmax,
        "Exposure":exposure,
        "WhiteB":WB
        }
    
    with open(file_path, "w", encoding="UTF-8") as file:
        file.write(str(trackbar_values))

def Hminimum(new):
    global Hmin
    Hmin = new

def Sminimum(new):
    global Smin
    Smin = new

def Vminimum(new):
    global Vmin
    Vmin = new

def Hmaximum(new):
    global Hmax
    Hmax = new

def Smaximum(new):
    global Smax
    Smax = new

def Vmaximum(new):
    global Vmax
    Vmax = new
    
def update_exposure(new):
    global exposure
    exposure = new
    camera.set(cv2.CAP_PROP_EXPOSURE, new)


def update_WB(new):
    global WB
    WB = new
    camera.set(cv2.CAP_PROP_WB_TEMPERATURE, new)
    

def main():
    global Hmin, Smin, Vmin, Hmax, Smax, Vmax, exposure, WB

    script_path = os.path.dirname(__file__)
    file_path = os.path.join(script_path, "threshold_values.txt")
    # This function should run successfully even when there is no text file in the folder
    Hmin, Smin, Vmin, Hmax, Smax, Vmax, exposure, WB = get_values_from_file(file_path)
    init_camera()
    # Do things
    
    WIN_NAME = "Original"
    cv2.namedWindow(WIN_NAME)
    
    cv2.createTrackbar("Hue min", WIN_NAME, int(Hmin), 179, Hminimum)
    cv2.createTrackbar("Sat min", WIN_NAME, int(Smin), 255, Sminimum)
    cv2.createTrackbar("Value min", WIN_NAME, int(Vmin), 255, Vminimum)
    cv2.createTrackbar("Hue max", WIN_NAME, int(Hmax), 179, Hmaximum)
    cv2.createTrackbar("Sat max", WIN_NAME, int(Smax), 255, Smaximum)
    cv2.createTrackbar("Value max", WIN_NAME, int(Vmax), 255, Vmaximum)
    cv2.createTrackbar("Exposure", WIN_NAME, int(exposure), 500, update_exposure)
    cv2.createTrackbar("WB", WIN_NAME, int(WB), 6500, update_WB)
    
    while True:
        
        # Read the image from the camera
        _, frame = camera.read()

        # convert BGR to HSV
        hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        # Colour detection limits
        lower_limits = np.array([Hmin, Smin, Vmin])
        upper_limits = np.array([Hmax, Smax, Vmax])

        # Our operations on the frame come here
        thresholded = cv2.inRange(hsv_frame, lower_limits, upper_limits)
    
        # Display the images
        cv2.imshow("Original", frame)
        cv2.imshow("Thresholded", thresholded)
    
        # Quit the program when "q" is pressed
        if (cv2.waitKey(1) & 0xFF) == ord("q"):
            break
    
    write_values_to_file(file_path)
    # When everything done, release the camera
    print("Closing program")
    camera.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()

