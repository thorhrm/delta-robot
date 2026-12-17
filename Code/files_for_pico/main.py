import time
import select
import sys
from machine import Pin, PWM
from math import *

class Config:
    """All configurable variables are in this class"""
    def __init__(self):
        # PINS
        self.AIRPUMP = Pin(11, Pin.OUT)
        self.CONVEYOR_SERVO = Pin(10, Pin.OUT)
        self.STEPPERS = {
        1 : {"step": Pin(16, Pin.OUT), # Sends pulses to move the motor
            "dir": Pin(17, Pin.OUT), # Determines the rotation direction
            "enable": Pin(22, Pin.OUT)}, # Enables/disables the motor driver
        2 : {"step": Pin(18, Pin.OUT), 
            "dir": Pin(19, Pin.OUT),
            "enable": Pin(22, Pin.OUT)},
        3 : {"step": Pin(20, Pin.OUT), 
            "dir": Pin(21, Pin.OUT),
            "enable": Pin(22, Pin.OUT)}}
        # Steppers share microstep and enable pins
        self.MS_1 = Pin(26, Pin.OUT)
        self.MS_2 = Pin(27, Pin.OUT)

        # STEPPER CONFIGURATIONS
        self.MICROSTEPS = 1 # 1; 2; 4; 8
        self.STEPPER_SLEEP = 4000 / self.MICROSTEPS
        self.GEAR_RATIO = 1
        self.STEPS_PER_REVOLUTION = 200
        self.STEPS_PER_DEG = self.STEPS_PER_REVOLUTION * self.MICROSTEPS * self.GEAR_RATIO / 360

        # ROBOT DIMENSIONS (mm)
        self.BASE_SIDE: float =  340
        self.END_EFFECTOR_SIDE: float = 100
        self.BICEP_LEN: float = 80
        self.FOREARM_LEN: float = 259.5

        # DELTA ARM CALIBRATION
        self.BALL_Z = -301
        self.OUTLET_X = -30
        self.OUTLET_Y = -150
        self.OUTLET_Z = -190
        self.PICKUP_WAIT_MS = 1000 # wait until suction complete
        self.RELEASE_WAIT_MS = 5000 # wait until release complete

        self.ROBOT_CENTER_X = 2 # replace with distance from robot's middle
        self.ROBOT_CENTER_Y = 8 # -"-


class Steppers:
    """
    Stepper move commands
    current_angles
    """
    def __init__(self, config, current_angles=[0.0, 0.0, 0.0]):
        self.config = config # Config class element
        self.current_angles = current_angles # Current motor angles in degrees

    def angles_to_steps(self, angle1, angle2, angle3):
        """Computes step counts from angles"""
        return [round(angle1 * self.config.STEPS_PER_DEGREE), round(angle2 * config.STEPS_PER_DEGREE), round(angle3 * config.STEPS_PER_DEGREE)]

    def move_steppers(self, steps):
        """Bresenham's line algorithm"""
        for i in range(len(steps)):
            if steps[i] >= 0:
                config.STEPPERS[i+1]["dir"].value(0) # up
            else:
                config.STEPPERS[i+1]["dir"].value(1) # down

        steps = [abs(s) for s in steps]
        max_steps = max(steps)

        errors = [0,0,0]

        for _ in range(max_steps):

            for i in range(3):
                errors[i] += steps[i]

                if errors[i] >= max_steps:
                    config.STEPPERS[i+1]["step"].value(0)
                    errors[i] -= max_steps

                time.sleep_us(config.STEPPER_SLEEP)
                config.STEPPERS[i+1]["step"].value(1)
                time.sleep_us(config.STEPPER_SLEEP)

    def disable(self):
        """Disable steppers"""
        for stepper in config.STEPPERS.items():
            stepper["enable"].value(1)

    def enable(self):
        """Enable steppers"""
        for stepper in config.STEPPERS.items():
            stepper["enable"].value(0)

    def init_microstep(self):
        """Assign correct values for correct microstep"""
        microstepping = self.config.MICROSTEP
        MS_1, MS_2 = config.MS_1, config.MS_2
        if microstepping == 1:
            MS_1.value(0)
            MS_2.value(0)
        if microstepping == 2:
            MS_1.value(1)
            MS_2.value(0)
        if microstepping == 4:
            MS_1.value(0)
            MS_2.value(1)
        if microstepping == 8:
            MS_1.value(1)
            MS_2.value(1)
        else:
            print("Invalid microstepping value!")

    def update_angles_state(self, new_angles:list):
        """Add new angles to angle state variable"""
        for i, _ in enumerate(self.current_angles):
            current_angles[i] = new_angles[i]


class Actuators:
    """Actuator commands"""
    def __init__(self, config):
        self.config = config

    def conveyor_on(self):
        self.config.CONVEYOR_SERVO.high()

    def conveyor_off(self):
        self.config.CONVEYOR_SERVO.low()

    def pump_on(self):
        self.config.AIRPUMP.high()

    def pump_off(self):
        self.config.AIRPUMP.low()


class Kinematics:
    """Math behind delta arms movements"""
    def __init__(self, config):
        self.config = config
        self.SQRT3  = sqrt(3.0)
        self.SIN30  = 0.5
        self.TAN30  = 1.0 / self.SQRT3
        self.TAN60  = self.SQRT3
        self.COS120 = -0.5
        self.SIN120 = self.SQRT3 / 2.0
        self.BASE_INRADIUS = self.config.BASE_SIDE / 2.0 * self.TAN30
        self.EFFECTOR_INRADIUS = self.config.END_EFFECTOR_SIDE / 2.0 * self.TAN30
        # Forward and inverse kinematics, only math
        # P = (x, y, z) -> (alpha, sigma, beta))
        # Upper arm y = L * cos(alpha) z = L * sin(alpha)
        # https://www.scribd.com/document/364956123/delta-robot-kinematics


    def calc_one_arm(self, x, y, z):
        """Angle of the arm, in the YZ plane, None if can't reach"""
        shoulder_y = - self.BASE_INRADIUS
        wrist_y = y - self.EFFECTOR_INRADIUS

        line_offset = (x**2 + wrist_y**2 + z**2 + config.BICEP_LEN**2 - config.FOREARM_LEN**2 - shoulder_y**2) / (2.0 * z)
        line_slope = (shoulder_y - wrist_y) / z

        discriminant = config.BICEP_LEN**2 * (1.0 + line_slope**2) - (line_offset + line_slope * shoulder_y)**2

        if discriminant < 0:
            return None

        elbow_y = (shoulder_y - line_offset * line_slope - sqrt(discriminant)) / (1.0 + line_slope**2)

        elbow_z = line_offset + line_slope * elbow_y

        angle = degrees(atan2(-elbow_z, shoulder_y - elbow_y))

        return angle

    def inverse_kinematics(self, x, y, z):
        """(x,y,z) -> (angle1, angle2, angle3), in degrees, returns None if unreachable"""
        angle1 = self.calc_one_arm(x, y, z)
        angle2 = self.calc_one_arm(x * self.COS120 + y * self.SIN120, y * self.COS120 - x * self.SIN120, z)
        angle3 = self.calc_one_arm(x * self.COS120 - y * self.SIN120, y * self.COS120 + x * self.SIN120, z)

        if None in (angle1, angle2, angle3):
            return None

        return angle1, angle2, angle3


class Reciever:
    """Communication between Pico and Pi"""
    def __init__(self):
        self._poll = select.poll()
        self._poll.register(sys.stdin, select.POLLIN)
        self._buffer = ""

    def recieve_coordinates(self):
        """
        Receive newline-terminated x, y coordinates over the Pico's USB serial.
        Return (x, y) when a complete message arrives, otherwise None.
        """

        while self._poll.poll(0):
            char = sys.stdin.read(1)

            if not char:
                break

            if char == "\n":
                message = self._buffer.strip()
                self._buffer = ""

                try:
                    x_text, y_text = message.split(",")
                    return float(x_text), float(y_text)
                except ValueError:
                    continue

            elif char != "\r":
                self._buffer += char

                if len(self._buffer) > 50:
                    self._buffer = ""

        return None


# Initialize classes
config = Config()
steppers = Steppers(config)
actuators = Actuators(config)
kinematics = Kinematics(config)
reciever = Reciever()


def main():
    """Main"""
    actuators.conveyor_off()
    steppers.init_microstep()

    #Initial rise
#     init_angles = kinematics.inverse_kinematics(OUTLET_X, OUTLET_Y, OUTLET_Z)
#
#     init_steps = steppers.angles_to_steps(
#             init_angles[0] - state.currentAngles[0],
#             init_angles[1] - state.currentAngles[1],
#             init_angles[2] - state.currentAngles[2]
#         )
#
#     steppers.move_steppers([init_steps[0], init_steps[1], init_steps[2]])
#     state.update_angles_state([init_angles[0], init_angles[1], init_angles[2]])

    try:
        while True:
            # Pi 4 sends a line such as "125,280\n" over USB.
            coordinates = reciever.recieve_coordinates()
            #print(coordinates)

            if coordinates is None:
                time.sleep_ms(10)
                continue

            camera_x, camera_y = coordinates
            print(f"ACK:{camera_x},{camera_y}")

            actuators.conveyor_off()
            ball_x = camera_x + config.ROBOT_CENTER_X
            ball_y = camera_y - config.ROBOT_CENTER_Y

            # These coordinates must already be in the robot's reference frame.
            ball_angles = kinematics.inverse_kinematics(
                ball_x, ball_y, config.BALL_Z
            )

            outlet_angles = kinematics.inverse_kinematics(
                config.OUTLET_X, config.OUTLET_Y, config.OUTLET_Z
            )


            # Refuse an impossible target before moving any motors.
            if ball_angles is None or outlet_angles is None:
                print("Kättesaamatu asukoht:", coordinates)
                continue

            angle1, angle2, angle3 = ball_angles
            print(angle1, angle2, angle3)
            steps1, steps2, steps3 = steppers.angles_to_steps(
                angle1 - steppers.current_angles[0],
                angle2 - steppers.current_angles[1],
                angle3 - steppers.current_angles[2])

            actuators.conveyor_off()
            steppers.move_steppers([steps1, steps2, steps3])
            steppers.update_angles_state([angle1, angle2, angle3])

            actuators.pump_on()
            time.sleep_ms(config.PICKUP_WAIT_MS)

            init_angles = kinematics.inverse_kinematics(0, 0, -200)

            init_steps = steppers.angles_to_steps(
                 init_angles[0] - steppers.current_angles[0],
                 init_angles[1] - steppers.current_angles[1],
                 init_angles[2] - steppers.current_angles[2])

            steppers.move_steppers([init_steps[0], init_steps[1], init_steps[2]])
            steppers.update_angles_state([init_angles[0], init_angles[1], init_angles[2]])

            # Move the ball to the outlet.
            angle1, angle2, angle3 = outlet_angles
            #angle1, angle2, angle3 = ball_angles
            steps1, steps2, steps3 = steppers.angles_to_steps(
                angle1 - steppers.current_angles[0],
                angle2 - steppers.current_angles[1],
                angle3 - steppers.current_angles[2])

            steppers.move_steppers([steps1, steps2, steps3])
            steppers.update_angles_state([angle1, angle2, angle3])

            actuators.pump_off()
            time.sleep_ms(config.RELEASE_WAIT_MS)

            init_angles = kinematics.inverse_kinematics(0, 0, -200)

            init_steps = steppers.angles_to_steps(
                 init_angles[0] - steppers.current_angles[0],
                 init_angles[1] - steppers.current_angles[1],
                 init_angles[2] - steppers.current_angles[2])

            steppers.move_steppers([init_steps[0], init_steps[1], init_steps[2]])
            steppers.update_angles_state([init_angles[0], init_angles[1], init_angles[2]])

            actuators.conveyor_on()
            print("DONE")

    finally:
        actuators.conveyor_off()
        actuators.pump_off()
        steppers.disable()

if __name__ == "__main__":
    main()
