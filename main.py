import gripper
import conveyor

def main():
    
    #Calibrate

    #Turn on conveyer
    conveyor.servo_on()

    while True:
        #Detect ball

        #If there is a ball

            #Turn off conveyer
            conveyor.servo_off()
            #Get coordinates of ball

            #Calculate angles of each stepper
            angle1, angle2, angle3 = inverse_kinematics(ball_x, ball_y, ball_z)


            #Move stepper motors

            #Turn on air pump
            gripper.turn_on_pump()

            #Pick up the ball

            #Go to outlet coordinates
            angle1, angle2, angle3 = inverse_kinematics(outlet_x, outlet_y, outlet_z)

            #Turn off the air pump
            gripper.turn_off_pump()

            #Turn on conveyer
            converyor.servo_on

main()