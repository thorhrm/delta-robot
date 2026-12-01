"""Pico: receive ball coordinates from Pi 4 and control the existing robot.

IMPORTANT: inverse_kinematics expects robot-relative millimetres, not raw
camera pixels. Only power the motors once the coordinate systems agree.
"""

import gripper
import conveyor
import state
import steppers
import kinematics
import time

from usb_receiver import receive_coordinates


BALL_Z = -250
OUTLET_X = 0
OUTLET_Y = 100
OUTLET_Z = -250


def main():
    conveyor.servo_off()
    gripper.turn_on_pump()

    #Initial rise
    init_angles = kinematics.inverse_kinematics(
                0, 0, -150
            )
    init_steps = steppers.angles_to_steps(
            init_angles[0] - state.currentAngles[0],
            init_angles[1] - state.currentAngles[1],
            init_angles[2] - state.currentAngles[2]
        )
    
    steppers.move_steppers([init_steps[0], init_steps[1], init_steps[2]])
    state.update_angles_state([init_angles[0], init_angles[1], init_angles[2]])
    

    try:
        while True:
            # Pi 4 sends a line such as "125,280\n" over USB.
            coordinates = receive_coordinates()

            if coordinates is None:
                time.sleep_ms(10)
                continue

            ball_x, ball_y = coordinates
            print("ACK:{},{}".format(ball_x, ball_y))

            # These coordinates must already be in the robot's reference frame.
            ball_angles = kinematics.inverse_kinematics(
                ball_x, ball_y, BALL_Z
            )

            outlet_angles = kinematics.inverse_kinematics(
                OUTLET_X, OUTLET_Y, OUTLET_Z
            )


            # Refuse an impossible target before moving any motors.
            if ball_angles is None or outlet_angles is None:
                print("Kättesaamatu asukoht:", coordinates)
                continue

            conveyor.servo_off()

            try:
                angle1, angle2, angle3 = ball_angles
                print(angle1, angle2, angle3)
                steps1, steps2, steps3 = steppers.angles_to_steps(
                    angle1 - state.currentAngles[0],
                    angle2 - state.currentAngles[1],
                    angle3 - state.currentAngles[2]
                )

                gripper.turn_on_pump()
                steppers.move_steppers([steps1, steps2, steps3])
                state.update_angles_state([angle1, angle2, angle3])

                # Move the ball to the outlet.
                #angle1, angle2, angle3 = outlet_angles
                angle1, angle2, angle3 = ball_angles
                steps1, steps2, steps3 = steppers.angles_to_steps(
                    angle1 - state.currentAngles[0],
                    angle2 - state.currentAngles[1],
                    angle3 - state.currentAngles[2]
                )

                steppers.move_steppers([steps1, steps2, steps3])
                state.update_angles_state([angle1, angle2, angle3])

            finally:
                gripper.turn_off_pump()
                conveyor.servo_off()

    finally:
        conveyor.servo_off()
        gripper.turn_off_pump()


if __name__ == "__main__":
    main()

