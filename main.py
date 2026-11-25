import gripper
import conveyor
import state
import steppers
import vision
import calibration

def main():
    camera = vision.init_camera()
    
    #Calibrate

    #Turn on conveyer
    conveyor.servo_on()

    while True:
        #Read the camera frame and threshold
        frame, thresholded, img_reversed = vision.get_thresholded_image(camera)

        #Detect ball
        coordinates, keypoints = vision.get_ball_coordinates(img_reversed)

        if coordinates:

            #Turn off conveyer
            conveyor.servo_off()
            #Get coordinates of ball
            ball_x, ball_y = coordinates[0]

            #Calculate angles of each stepper
            angle1, angle2, angle3 = inverse_kinematics(ball_x, ball_y, ball_z)
            steps1, steps2, steps3 = angles_to_steps(angle1 - state.currentAngles[0], angle2 - state.currentAngles[1], angle3 - state.currentAngles[2])
            

            #Move stepper motors
            move_steppers([steps1, steps2, steps3])
            update_angles_state([angle1 - state.currentAngles[0], angle2 - state.currentAngles[1], angle3 - state.currentAngles[2]])


            #Turn on air pump
            gripper.turn_on_pump()

            #Pick up the ball

            #Go to outlet coordinates
            angle1, angle2, angle3 = inverse_kinematics(outlet_x, outlet_y, outlet_z)
            steps1, steps2, steps3 = angles_to_steps(angle1 - state.currentAngles[0], angle2 - state.currentAngles[1], angle3 - state.currentAngles[2])
            move_steppers([steps1, steps2, steps3])
            update_angles_state([angle1 - state.currentAngles[0], angle2 - state.currentAngles[1], angle3 - state.currentAngles[2]])


            #Turn off the air pump
            gripper.turn_off_pump()

            #Turn on conveyer
            converyor.servo_on()

main()