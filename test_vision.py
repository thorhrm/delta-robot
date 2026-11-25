
import cv2
import time
import vision
import vision_config
import calibration


WIN_NAME = "Original"

# Kaamera käivitamine
camera = vision.init_camera()

try:
    if not camera.isOpened():
        raise RuntimeError("Kaamerat ei õnnestunud avada!")

    # Akende loomine
    cv2.namedWindow(WIN_NAME)
    cv2.namedWindow("Thresholded")

    # Hiireklõpsudega nurkade valimine
    cv2.setMouseCallback(WIN_NAME, calibration.select_corner)

    # Ümaruse parameetrite liugurid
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

        # Kaamerapildi lugemine ja lävendamine
        frame, thresholded, img_reversed = vision.get_thresholded_image(camera)

        # Pallide tuvastamine
        coordinates, keypoints = vision.get_ball_coordinates(img_reversed)

        # FPS-i arvutamine
        new_frame_time = time.perf_counter()

        elapsed = new_frame_time - prev_frame_time
        fps = 1 / elapsed if elapsed > 0 else 0

        prev_frame_time = new_frame_time

        # Tuvastatud pallide märgistamine
        img = cv2.drawKeypoints(
            frame.copy(),
            keypoints,
            None,
            (0, 255, 0),
            cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS
        )

        # FPS-i kuvamine
        cv2.putText(
            img, f"FPS: {fps:.1f}",
            (5, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            1, (0, 255, 0), 2
        )

        # Valitud nurkade märgistamine
        for x, y in calibration.corners:
            cv2.circle(img, (x, y), 5, (255, 0, 0), -1)

        # Kalibreerimise oleku kuvamine
        cv2.putText(
            img,
            f"Nurgad: {len(calibration.corners)}/4",
            (5, 60),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6, (255, 0, 0), 2
        )

        # Pallide koordinaatide kuvamine
        for i, kp in enumerate(keypoints):

            x_coord = int(kp.pt[0])
            y_coord = int(kp.pt[1])

            top_x, top_y = coordinates[i]

            # Algsed kaamerakoordinaadid
            cv2.putText(
                img,
                f"{x_coord}, {y_coord} px",
                (x_coord - 50, y_coord - 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5, (0, 255, 0), 1
            )

            # Teisendatud koordinaadid pärast kalibreerimist
            if calibration.perspective_matrix is not None:

                cv2.putText(
                    img,
                    f"{top_x:.1f}, {top_y:.1f}",
                    (x_coord - 50, y_coord + 35),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5, (0, 0, 255), 1
                )

        # Koordinaatide väljastamine terminali
        if coordinates:
            print("Pallide koordinaadid:", coordinates)

        # Piltide kuvamine
        cv2.imshow(WIN_NAME, img)
        cv2.imshow("Thresholded", thresholded)

        key = cv2.waitKey(1) & 0xFF

        # Kalibreerimise lähtestamine
        if key == ord("r"):
            calibration.corners.clear()
            calibration.perspective_matrix = None
            print("Kalibreerimine lähtestatud!")

        # Programmi sulgemine
        if key == ord("q"):
            break

finally:
    # Kaamera vabastamine ja akende sulgemine
    vision.close_vision(camera)
    cv2.destroyAllWindows()
