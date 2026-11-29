import config

def servo_on():
    config.conveyorServo.high()

def servo_off():
    config.conveyorServo.low()
