#import gripper
#import conveyor
import state
import steppers
import vision
import calibration
import kinematics
import time

def main():
    camera = vision.init_camera()
    
    #Calibrate

    #Turn on conveyer
    #conveyor.on()

    while True:
        #Read the camera frame and threshold
        frame, thresholded, img_reversed = vision.get_thresholded_image(camera)

        #Detect ball
        coordinates, keypoints = vision.get_ball_coordinates(img_reversed)

        if coordinates:

            #Turn off conveyer
            print("conveyor off")
            #conveyor.off()
            
            #Get coordinates of ball
            ball_x, ball_y = coordinates[0]

            #Calculate angles of each stepper
            
            #placeholders
            ball_x = 0
            ball_y = 0
            ball_z = -300
            
            angle1, angle2, angle3 = kinematics.inverse_kinematics(ball_x, ball_y, ball_z)
            steps1, steps2, steps3 = steppers.angles_to_steps(angle1 - state.currentAngles[0], angle2 - state.currentAngles[1], angle3 - state.currentAngles[2])
            
            #Turn on air pump
            #gripper.turn_on_pump()

            #Move stepper motors
            steppers.move_steppers([steps1, steps2, steps3])
            state.update_angles_state([angle1 - state.currentAngles[0], angle2 - state.currentAngles[1], angle3 - state.currentAngles[2]])

            #Pick up the ball
            
            time.sleep(1)
            
            #placeholders
            outlet_x = 0
            outlet_y = 0
            outlet_z = -259
            
            #Go to outlet coordinates
            angle1, angle2, angle3 = kinematics.inverse_kinematics(outlet_x, outlet_y, outlet_z)
            steps1, steps2, steps3 = steppers.angles_to_steps(angle1 - state.currentAngles[0], angle2 - state.currentAngles[1], angle3 - state.currentAngles[2])
            steppers.move_steppers([steps1, steps2, steps3])
            state.update_angles_state([angle1 - state.currentAngles[0], angle2 - state.currentAngles[1], angle3 - state.currentAngles[2]])

            time.sleep(5)

            #Turn off the air pump
            #gripper.turn_off_pump()

            #Turn on conveyer
            print("conveyor on")
            #conveyor.on()

if __name__ == "__main__":
    main()