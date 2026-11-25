
import vision

camera, WIN_NAME, prev_frame_time = vision.init_vision()

try:
    while True:
        frame, thresholded, img_reversed = vision.get_thresholded_image(camera)

        coordinates, keypoints = vision.get_ball_coordinates(img_reversed)

        fps, prev_frame_time = vision.get_fps(prev_frame_time)

        print("Pallide koordinaadid:", coordinates)

        quit_program = vision.show_images(
            frame, thresholded, keypoints,
            coordinates, fps, WIN_NAME
        )

        if quit_program:
            break

finally:
    vision.close_vision(camera)
