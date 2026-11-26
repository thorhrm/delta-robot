import gripper
import conveyor
import state
import steppers
import kinematics

def main():
    
    #Calibrate

    #Turn on conveyer
    conveyor.on()

    while True:
        #Detect ball

        #If there is a ball

            #Turn off conveyer
            conveyor.off()
            #Get coordinates of ball

            #Calculate angles of each stepper
            angle1, angle2, angle3 = kinematics.inverse_kinematics(ball_x, ball_y, ball_z)
            steps1, steps2, steps3 = steppers.angles_to_steps(angle1 - state.currentAngles[0], angle2 - state.currentAngles[1], angle3 - state.currentAngles[2])
            

            #Move stepper motors
            steppers.move_steppers([steps1, steps2, steps3])
            state.update_angles_state([angle1 - state.currentAngles[0], angle2 - state.currentAngles[1], angle3 - state.currentAngles[2]])


            #Turn on air pump
            gripper.turn_on_pump()

            #Pick up the ball

            #Go to outlet coordinates
            angle1, angle2, angle3 = kinematics.inverse_kinematics(outlet_x, outlet_y, outlet_z)
            steps1, steps2, steps3 = steppers.angles_to_steps(angle1 - state.currentAngles[0], angle2 - state.currentAngles[1], angle3 - state.currentAngles[2])
            steppers.move_steppers([steps1, steps2, steps3])
            state.update_angles_state([angle1 - state.currentAngles[0], angle2 - state.currentAngles[1], angle3 - state.currentAngles[2]])


            #Turn off the air pump
            gripper.turn_off_pump()

            #Turn on conveyer
            conveyor.on()

if __name__ == "__main__":
    main()