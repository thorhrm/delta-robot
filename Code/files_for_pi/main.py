"""Raspberry Pi 4: find a ball with vision.py and send x,y to Pico via USB.

The Pico runs its existing motor-control program. Nothing on the Pico needs
to be changed for this sender if it already accepts lines like '125,280\n'.
"""

import time

import cv2
import serial
import vision as vision
import calibration as calibration


PICO_PORT = "/dev/ttyACM0"
BAUD_RATE = 115200
CALIBRATION_WINDOW = "Plaadi nelja nurga valimine"

STABLE_TIME = 0.6
STABLE_DISTANCE = 1.5 


def calibrate_plate(camera):
    """Require four mouse clicks before any coordinates are sent to Pico."""
    calibration.corners.clear()
    calibration.perspective_matrix = None

    print("Vali nurgad järjekorras:")
    print("1. ülemine vasak  2. ülemine parem")
    print("3. alumine parem 4. alumine vasak")
    print("Kinnita Enteriga, alusta uuesti R-ga või katkesta Q-ga.")

    cv2.namedWindow(CALIBRATION_WINDOW)
    cv2.setMouseCallback(CALIBRATION_WINDOW, calibration.select_corner)

    try:
        while True:
            frame, _, _ = vision.get_thresholded_image(camera)

            for index, (x, y) in enumerate(calibration.corners, start=1):
                cv2.circle(frame, (x, y), 6, (0, 255, 0), -1)
                cv2.putText(frame, str(index), (x + 8, y - 8),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

            if len(calibration.corners) > 1:
                points = calibration.corners
                for first, second in zip(points, points[1:]):
                    cv2.line(frame, tuple(first), tuple(second), (0, 255, 0), 2)
                if len(points) == 4:
                    cv2.line(frame, tuple(points[-1]), tuple(points[0]),
                             (0, 255, 0), 2)

            instruction = ("4/4 - vajuta ENTER" if calibration.perspective_matrix is not None
                           else "Valitud: {}/4".format(len(calibration.corners)))
            cv2.putText(frame, instruction, (10, 25),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 255), 2)
            cv2.imshow(CALIBRATION_WINDOW, frame)

            key = cv2.waitKey(1) & 0xFF
            if key == ord("q") or key == 27:
                raise KeyboardInterrupt("Kalibreerimine katkestati")
            
            if key == ord("r"):
                calibration.corners.clear()
                calibration.perspective_matrix = None
                print("Nurgad lähtestatud. Vali uuesti.")
                
            if key in (10, 13) and calibration.perspective_matrix is not None:
                print("Plaadi kalibreerimine valmis. Alustan pallituvastust.")
                return
    finally:
        cv2.destroyWindow(CALIBRATION_WINDOW)


def main():
    camera = vision.init_camera()

    pico_busy = False

    try:
        if not camera.isOpened():
            raise RuntimeError("Kaamerat ei õnnestunud avada")

        # Do not open the Pico USB port until calibration has been confirmed.
        calibrate_plate(camera)

        with serial.Serial(PICO_PORT, BAUD_RATE, timeout=0) as pico:
            time.sleep(3)
            ball_sent = False
            empty_frames = 0

            stable_position = None
            stable_since = None    

            while True:
                _, _, img_reversed = vision.get_thresholded_image(camera)
                coordinates, _ = vision.get_ball_coordinates(img_reversed)

                if coordinates:
                    
                    
                    empty_frames = 0

                    if not ball_sent:
                        current_position = coordinates[0]
                        current_time = time.monotonic()

                        if stable_position is None:
                            stable_position = current_position
                            stable_since = current_time

                        else:
                            dx = current_position[0] - stable_position[0]
                            dy = current_position[1] - stable_position[1]

                            distance = (dx**2 + dy **2)**0.5

                            if distance > STABLE_DISTANCE:
                                stable_position = current_position
                                stable_since = current_time
                        
                            if current_time - stable_since >= STABLE_TIME and not pico_busy:

                                y, x = current_position
                                #x = -x
                                y = -y

                                message = f"{x:.2f},{y:.2f}\n"
                                sent_bytes = pico.write(message.encode("ascii"))
                                pico.flush()
                                print("Pall peatunud! Saadetud Picole:", x, y)
                                print("Usb kaudu kirjutatud baite: ", sent_bytes)

                                ball_sent = True
                                pico_busy = True
                else:
                    stable_position = None
                    stable_since = None

                    # Allow next ball only after 10 consecutive empty frames
                    if empty_frames == 0:
                        ball_sent = False
                    

                # Read messages from Pico
                if pico.in_waiting:
                    response = pico.read(pico.in_waiting).decode(
                        "utf-8", errors="replace"
                    ).strip()

                    if response:
                        if "DONE" in response:
                            pico_busy = False

                        print("Pico vastus:", response)

                time.sleep(0.1)

    except KeyboardInterrupt:
        print("Programm peatatud")
    finally:
        vision.close_vision(camera)
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()



