#Robot dimensions, camera presets, GPIO pins, motor speeds etc.
from machine import Pin, PWM

#PINOUTS

#Airpump
airPump = Pin(10, Pin.Out)

#Non-continuous servo of conveyer
conveyorServo = PWM(Pin(xx))
conveyorServo.freq(50)


#Stepper motors

steppers: {
1 : {
    "step": Pin(17, Pin.OUT), #Sends pulses to move the motor
    "dir": Pin(18, Pin.OUT), #Determines the rotation direction 1 if positive direction 0 if negative
    "enable": Pin(19, Pin.OUT) # Enables/disables the motor driver
},
2 : {
    "step": Pin(20, Pin.OUT), 
    "dir": Pin(21, Pin.OUT),
    "enable": Pin(22, Pin.OUT)
},
3 : {
    "step": Pin(23, Pin.OUT), 
    "dir": Pin(24, Pin.OUT),
    "enable": Pin(25, Pin.OUT)
}
}

#Stepper params
microstepping = 4
gearRatio = 1
fullStepsPerRevolution = 200
stepsPerDegree = fullStepsPerRevolution * microstepping * gearRatio / 360



#DIMENSIONS
#Robot dimensions (mm)
upperEffectorSide: float = 457.3
endEffectorSide: float = 115.0
upperArmLength: float = 112.0
lowerArmLength: float = 232.0
