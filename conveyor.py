from config import conveyorServo

def on():
    conveyorServo.duty_ns(1600000) # forward, 1400000 if needs the other way

def off():
    conveyorServo.duty_u16(0)