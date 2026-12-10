
import cv2
import time
import vision as vision
import vision_config as vision_config
import calibration as calibration


WIN_NAME = "Original"

camera = vision.init_camera()

try:
    if not camera.isOpened():
        raise RuntimeError("Kaamerat ei õnnestunud avada!")

    cv2.namedWindow(WIN_NAME)
    cv2.namedWindow("Thresholded")

    cv2.setMouseCallback(WIN_NAME, calibration.select_corner)

    cv2.createTrackbar(
        "minCirc", WIN_NAME,
        vision_config.minCircularity, 100,
        vision.update_minCircularity
    )

    cv2.createTrackbar(
        "maxCirc", WIN_NAME,
        vision_config.maxCircularity, 100,
        vision.update_maxCircularity
    )

    prev_frame_time = time.perf_counter()

    while True:

        frame, thresholded, img_reversed = vision.get_thresholded_image(camera)

        coordinates, keypoints = vision.get_ball_coordinates(img_reversed)

        new_frame_time = time.perf_counter()

        elapsed = new_frame_time - prev_frame_time
        fps = 1 / elapsed if elapsed > 0 else 0

        prev_frame_time = new_frame_time

        img = cv2.drawKeypoints(
            frame.copy(),
            keypoints,
            None,
            (0, 255, 0),
            cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS
        )

        cv2.putText(
            img, f"FPS: {fps:.1f}",
            (5, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            1, (0, 255, 0), 2
        )

        for x, y in calibration.corners:
            cv2.circle(img, (x, y), 5, (255, 0, 0), -1)

        cv2.putText(
            img,
            f"Nurgad: {len(calibration.corners)}/4",
            (5, 60),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6, (255, 0, 0), 2
        )

        for i, kp in enumerate(keypoints):

            x_coord = int(kp.pt[0])
            y_coord = int(kp.pt[1])
            suurus = int(kp.size)
            print(suurus)

            top_x, top_y = coordinates[i]

           
            cv2.putText(
                img,
                f"{x_coord}, {y_coord} px",
                (x_coord - 50, y_coord - 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5, (0, 255, 0), 1
            )

            
            if calibration.perspective_matrix is not None:

                cv2.putText(
                    img,
                    f"{top_x:.1f}, {top_y:.1f}",
                    (x_coord - 50, y_coord + 35),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5, (0, 0, 255), 1
                )

        
        if coordinates:
            print("Pallide koordinaadid:", coordinates)

        
        cv2.imshow(WIN_NAME, img)
        cv2.imshow("Thresholded", thresholded)

        key = cv2.waitKey(1) & 0xFF

        
        if key == ord("r"):
            calibration.corners.clear()
            calibration.perspective_matrix = None
            print("Kalibreerimine lähtestatud!")

        
        if key == ord("q"):
            break

finally:
    vision.close_vision(camera)
    cv2.destroyAllWindows()
