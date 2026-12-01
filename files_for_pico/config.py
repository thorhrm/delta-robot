#Robot dimensions, camera presets, GPIO pins, motor speeds etc.
from machine import Pin, PWM

#PINOUTS

#Airpump
airPump = Pin(11, Pin.OUT)

#Non-continuous servo of conveyer
conveyorServo = Pin(10, Pin.OUT)

#Stepper motors

steppers = {
1 : {
    "step": Pin(16, Pin.OUT), #Sends pulses to move the motor
    "dir": Pin(17, Pin.OUT), #Determines the rotation direction
    "enable": Pin(22, Pin.OUT) # Enables/disables the motor driver
},
3 : {
    "step": Pin(18, Pin.OUT), 
    "dir": Pin(19, Pin.OUT),
    "enable": Pin(22, Pin.OUT)
},
2 : {
    "step": Pin(20, Pin.OUT), 
    "dir": Pin(21, Pin.OUT),
    "enable": Pin(22, Pin.OUT)
}
}

#Stepper params
microstepping = 1
gearRatio = 1
fullStepsPerRevolution = 200
stepsPerDegree = fullStepsPerRevolution * microstepping * gearRatio / 360

#DIMENSIONS
#Robot dimensions (mm)
baseSide: float =  340
endEffectorSide: float = 81.6
bicepLen: float = 80
forearmLen: float = 259.5

