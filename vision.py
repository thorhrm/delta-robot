# Kaamerapildi lugemine ja pallide tuvastamine

import cv2
import numpy as np
import vision_config
import calibration

# Lävendamise ja kaamera parameetrite lugemine failist
Hmin, Smin, Vmin, Hmax, Smax, Vmax, exposure, WB = vision_config.get_values_from_file(
    vision_config.THRESHOLD_FILE)

# Pallituvastuse parameetrid
blobparams = cv2.SimpleBlobDetector_Params()

blobparams.filterByArea = vision_config.filterByArea
blobparams.minArea = vision_config.minArea
blobparams.maxArea = vision_config.maxArea

blobparams.filterByCircularity = vision_config.filterByCircularity
blobparams.minCircularity = vision_config.minCircularity / 100
blobparams.maxCircularity = vision_config.maxCircularity / 100

blobparams.filterByInertia = vision_config.filterByInertia
blobparams.filterByConvexity = vision_config.filterByConvexity

blobparams.minDistBetweenBlobs = vision_config.minDistBetweenBlobs

detector = cv2.SimpleBlobDetector_create(blobparams)

def update_minCircularity(new):
    """
    Uuendab pallide tuvastamisel kasutatavat
    minimaalset ümaruse parameetrit.
    """
    global detector

    blobparams.minCircularity = new / 100
    detector = cv2.SimpleBlobDetector_create(blobparams)


def update_maxCircularity(new):
    """
    Uuendab pallide tuvastamisel kasutatavat
    maksimaalset ümaruse parameetrit.
    """
    global detector

    blobparams.maxCircularity = new / 100
    detector = cv2.SimpleBlobDetector_create(blobparams)


def init_camera():
    """
    Käivitab kaamera ja seadistab särituse,
    valge tasakaalu ning pildi resolutsiooni.
    Tagastab kaamera objekti.
    """
    camera = cv2.VideoCapture(
        vision_config.CAMERA_INDEX, cv2.CAP_V4L2
    )

    camera.set(cv2.CAP_PROP_AUTO_EXPOSURE, 1)
    camera.set(cv2.CAP_PROP_AUTO_WB, 0)

#     camera.set(
#         cv2.CAP_PROP_FOURCC,
#         cv2.VideoWriter_fourcc("M", "J", "P", "G")
#     )

    camera.set(cv2.CAP_PROP_FRAME_WIDTH, vision_config.FRAME_WIDTH)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, vision_config.FRAME_HEIGHT)
    camera.set(cv2.CAP_PROP_BUFFERSIZE, vision_config.BUFFER_SIZE)

    camera.set(cv2.CAP_PROP_EXPOSURE, exposure)
    camera.set(cv2.CAP_PROP_WB_TEMPERATURE, WB)

    return camera


def get_thresholded_image(camera):
    """
    Loeb kaamerast pildi ja lävendab selle HSV värviruumis.
    Tagastab algse, lävendatud ja inverteeritud pildi.
    """
    ret, frame = camera.read()

    if not ret:
        raise RuntimeError("Kaamerast ei õnnestunud pilti lugeda!")

    # BGR värviruumist HSV värviruumi teisendamine
    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Värvide tuvastamise piirväärtused
    lower_limits = np.array([Hmin, Smin, Vmin])
    upper_limits = np.array([Hmax, Smax, Vmax])

    # Pildi lävendamine
    thresholded = cv2.inRange(
        hsv_frame, lower_limits, upper_limits
    )

    # Lävendatud pildi inverteerimine
    img_reversed = cv2.bitwise_not(thresholded)

    # Valge ääre lisamine pildile
    img_reversed = cv2.rectangle(
        img_reversed,
        (0, 0),
        (vision_config.FRAME_WIDTH - 1,
         vision_config.FRAME_HEIGHT - 1),
        (255, 255, 255),
        2
    )

    return frame, thresholded, img_reversed


def get_ball_coordinates(img_reversed):
    """
    Tuvastab pildilt pallid ja leiab nende koordinaadid.
    Teisendab koordinaadid plaadi pealtvaatesse.
    Tagastab koordinaadid ja tuvastatud võtmepunktid.
    """
    keypoints = detector.detect(img_reversed)
    coordinates = []

    if keypoints:
        for kp in keypoints:
            x_coord = int(kp.pt[0])
            y_coord = int(kp.pt[1])

            # Koordinaatide perspektiiviteisendus
            top_x, top_y = calibration.transform_point(
                x_coord, y_coord
            )

            coordinates.append((top_x, top_y))

    return coordinates, keypoints

def close_vision(camera):
    """
    Vabastab kaamera.
    """
    camera.release()
