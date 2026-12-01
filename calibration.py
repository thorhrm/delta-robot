import time
import cv2
import numpy as np
import vision_config

corners = []
perspective_matrix = None


def calibrate_steppers():
    import steppers
    import state

    steppers.disable()
    time.sleep(0.1)
    state.update_angles_state([90.0, 90.0, 90.0])
    steppers.enable()

def select_corner(event, x, y, flags, param):
    """
    Allows to choose 4 corners form the camera frame
    calculates the perspective matrix
    """
    global perspective_matrix

    if event == cv2.EVENT_LBUTTONDOWN and len(corners) < 4:
        corners.append([x, y])

        print(f"Nurk {len(corners)}: ({x}, {y})")

        if len(corners) == 4:
            src_points = np.float32(corners)

            dst_points = np.float32([
                [0, 0],
                [vision_config.PLATE_WIDTH, 0],
                [vision_config.PLATE_WIDTH, vision_config.PLATE_HEIGHT],
                [0, vision_config.PLATE_HEIGHT]
            ])

            perspective_matrix = cv2.getPerspectiveTransform(
                src_points, dst_points
            )

            print("Kalibreerimine valmis!")


def transform_point(x, y):
    """
    Converts the camera coordinates to top-down coordinates
    using perspective matrix
    """
    if perspective_matrix is not None:
        point = np.array(
            [x, y], dtype=np.float32
        ).reshape(1, 1, 2)

        corrected = cv2.perspectiveTransform(
            point, perspective_matrix
        )

        top_x, top_y = corrected[0][0]

        return round(float(top_x), 2), round(float(top_y), 2)

    return x, y
