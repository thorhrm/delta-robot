import os

# Plate dimensions
PLATE_WIDTH = 100
PLATE_HEIGHT = 100

# Camera settings
CAMERA_INDEX = 0
FRAME_WIDTH = 640
FRAME_HEIGHT = 320
BUFFER_SIZE = 1

# Default camera parameters
exposure = 300
WB = 4000

# Default HSV thresholds
Hmin = 0
Smin = 0
Vmin = 0
Hmax = 179
Smax = 255
Vmax = 255

# Blob detector parameters
minCircularity = 5
maxCircularity = 100

minArea = 50
maxArea = 100000
minDistBetweenBlobs = 50

filterByArea = True
filterByCircularity = True
filterByInertia = False
filterByConvexity = False

# Threshold settings file
THRESHOLD_FILE = "threshold_values.txt"


def get_values_from_file(file_path):
    """
    Reads camera and threshold parameters from a file.
    Returns default values if the file does not exist.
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
