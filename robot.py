""" Robot movemement commands """
from machine import Pin
import time

microstep = 2
min_wait = 5
max_speed = 800 / microstep # goes to sleep_us

def rotate_deg(deg, dir, step):
    # Calculate one degree according to microstep level
    one_deg = 1.8 / microstep
    steps = round(abs(deg) / one_deg, 0)
    
    # TODO is it correct or does it need to be reversed?
    if deg > 0:
        dir.value(0)
        time.sleep_us(min_wait)
    elif deg < 0:
        dir.value(1)
        time.sleep_us(min_wait)
    else:
        return 0
    
    # Rotate servo
    for i in range(steps):
        step.value(1)
        time.sleep_us(max_speed*2)
        step.value(0)
        time.sleep_us(max_speed*2)
    return 1

def main():
    step = Pin(17, Pin.OUT)
    dir = Pin(16, Pin.OUT)

    while True:
        rotate_deg(-360, dir, step)
        break

if __name__ == "__main__":
    main()

