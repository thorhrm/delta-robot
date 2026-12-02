#Vacuum pump and solenoid valve control
from config import airPump

def turn_on_pump():
    airPump.high()

def turn_off_pump():
    airPump.low()

