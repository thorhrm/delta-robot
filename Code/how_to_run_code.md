# Delta Robot — Guide on how to run the code

Project D · Group 22

## 1. Required software

- Raspberry Pi with Raspberry Pi OS and Python 3.
- Raspberry Pi Pico with [MicroPython firmware](https://micropython.org/download/RPI_PICO/).
- OpenCV, NumPy and pySerial for camera processing and USB communication.
- Thonny IDE for uploading files to the Pico.
- A graphical desktop, VNC or X11 forwarding for camera calibration.

Install the required packages on the Raspberry Pi:

```bash
sudo apt update
sudo apt install python3 python3-opencv python3-numpy python3-serial thonny
```

## 2. File placement

The Raspberry Pi  handles camera processing and sends ball coordinates over USB. The Pico controls the motors, conveyor and vacuum gripper.

**Raspberry Pi — `~/project-d/Code/files_for_pi`:**

```text
main.py
vision.py
vision_config.py
calibration.py
threshold_values.txt
thresholder.py       
test_vision.py       
```

**Raspberry Pi Pico — `~/project-d/Code/files_for_pico`:**

```text
main.py
usb_receiver.py
config.py
steppers.py
kinematics.py
state.py
conveyor.py
gripper.py
```

Use Thonny with the MicroPython (Raspberry Pi Pico) interpreter to save the Pico files directly to the device. Use the updated, separate versions of `main.py` for each device. The Pi's camera modules must not import Pico hardware modules at startup.

## 3. Configuration

Set the actual tray dimensions in `vision_config.py` (millimetres):

```python
PLATE_WIDTH = 50
PLATE_HEIGHT = 50
```

If necessary, adjust the camera index and use `thresholder.py` to tune ball detection. Verify the coordinate axis mapping and the robot's origin, pickup height and outlet coordinates in the respective `main.py` files. Check GPIO settings in the Pico's `config.py` and ensure `state.currentAngles` matches the physical starting position.

## 4. Starting the robot

1. With actuator power off, connect the webcam and Pico to the Raspberry Pi using USB.
2. Close Thonny completely and reconnect the Pico so its `main.py` starts automatically.
3. Open a terminal with graphical display access and run (**make sure Thonny is closed**, otherwise Pi cannot send information via USB serial):

   ```bash
   cd ~/project-d/Code/files_for_pi
   python3 main.py
   ```

   When using SSH, XQuartz and connecting with the command `ssh -Y pi@<IP-address>` can provide graphical access.
4. Select the tray corners in order: top-left, top-right, bottom-right, bottom-left. Press **Enter** to confirm. Press **R** to reset or **Q** to cancel.
5. Verify the robot's starting position and clear its working area before enabling actuator power.

Calibration is required once per program run, provided the camera and tray remain stationary.

## 5. Operating cycle

1. The conveyor delivers a ball to the tray.
2. The camera detects the ball and waits until it remains within 1.5 mm of a reference position for 0.6 seconds.
3. The Pi sends its coordinates over USB. The Pico returns an `ACK` message.
4. The Pico stops the conveyor, picks up the ball and releases it at the outlet.
5. The conveyor restarts.

## 6. Troubleshooting and stopping

| Problem | Solution |
| --- | --- |
| Camera does not open | Check `ls /dev/video*`, the camera index and other camera processes. |
| USB port busy / no ACK | Close Thonny, check `fuser -v /dev/ttyACM0` (should show nothing) to see if anything is using the USB serial, verify Pico files and restart the Pico. |
| No graphical display | Use the desktop, VNC or X11 forwarding. |
| Incorrect robot movement | Verify tray dimensions, axis mapping, offsets and motor starting angles. If still not behaving like it should, make sure you have connected everything to the right pins|

Press **Ctrl+C** to stop the Pi program. This does not stop the Pico automatically; use the hardware stop or safely disconnect actuator power to stop the robot.

