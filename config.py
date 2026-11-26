#Robot dimensions, camera presets, GPIO pins, motor speeds etc.
from machine import Pin, PWM

#PINOUTS

#Airpump
airPump = Pin(10, Pin.OUT)

#Non-continuous servo of conveyer

#conveyorServo = PWM(Pin(xx))
#conveyorServo.freq(50)


#Stepper motors

steppers = {
1 : {
    "step": Pin(16, Pin.OUT), #Sends pulses to move the motor
    "dir": Pin(17, Pin.OUT), #Determines the rotation direction 1 if positive direction 0 if negative
    "enable": Pin(25, Pin.OUT) # Enables/disables the motor driver - 25 is pico LED pin since we dont use enable actually
},
2 : {
    "step": Pin(18, Pin.OUT), 
    "dir": Pin(19, Pin.OUT),
    "enable": Pin(25, Pin.OUT)
},
3 : {
    "step": Pin(20, Pin.OUT), 
    "dir": Pin(21, Pin.OUT),
    "enable": Pin(25, Pin.OUT)
}
}

#Stepper params
microstepping = 1
gearRatio = 1
fullStepsPerRevolution = 200
stepsPerDegree = fullStepsPerRevolution * microstepping * gearRatio / 360



#DIMENSIONS
#Robot dimensions (mm)
baseSide: float = 355
endEffectorSide: float = 81.6
bicepLen: float = 80
forearmLen: float = 260
""" 
upperEffectorSide: float = 457.3
endEffectorSide: float = 115.0
upperArmLength: float = 112.0
lowerArmLength: float = 232.0 """
