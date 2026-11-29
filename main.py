import gripper
import conveyor
import state
import steppers
#import vision
#import calibration
import kinematics
import time

def calibrate_steppers():
    """Let the steppers fall to the bottom and reset the location"""
    steppers.disable()
    time.sleep(1)
    state.update_angles_state([90.0, 90.0, 90.0])
    steppers.enable()

def main():
    #camera = vision.init_camera()
    
    #Calibrate

    #Turn on conveyer
    conveyor.servo_on()
    calibrate_steppers()
    while True:
        #Read the camera frame and threshold
        #frame, thresholded, img_reversed = vision.get_thresholded_image(camera)

        #Detect ball
        #coordinates, keypoints = vision.get_ball_coordinates(img_reversed)
        
        if True:
            #placeholders
            ball_x = -50
            ball_y = 0
            ball_z = -220
            
            angle1, angle2, angle3 = kinematics.inverse_kinematics(ball_x, ball_y, ball_z)
            print(f'Move to: {angle1}, {angle2}, {angle3}')
            
            steps1, steps2, steps3 = steppers.angles_to_steps(angle1 - state.currentAngles[0], angle2 - state.currentAngles[1], angle3 - state.currentAngles[2])
            
            #Turn on air pump
            gripper.turn_on_pump()

            #Move stepper motors
            steppers.move_steppers([steps1, steps2, steps3])
            state.update_angles_state([angle1, angle2, angle3])
            print(state.currentAngles[0],state.currentAngles[1],state.currentAngles[2])
            #Pick up the ball
            conveyor.servo_on()
            time.sleep(1)
            #placeholders
            outlet_x = 50
            outlet_y = 0
            outlet_z = -220
            
            #Go to outlet coordinates
            angle1, angle2, angle3 = kinematics.inverse_kinematics(outlet_x, outlet_y, outlet_z)
            steps1, steps2, steps3 = steppers.angles_to_steps(angle1 - state.currentAngles[0], angle2 - state.currentAngles[1], angle3 - state.currentAngles[2])
            steppers.move_steppers([steps1, steps2, steps3])
            state.update_angles_state([angle1, angle2, angle3])
            
            time.sleep(1)
            #Turn off the air pump
            gripper.turn_off_pump()
            

            #Turn on conveyer
            conveyor.servo_off()
            time.sleep(1)
if __name__ == "__main__":
    main()

