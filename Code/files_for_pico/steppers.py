import config
import time

def angles_to_steps(angle1, angle2, angle3):
    print(angle1, angle2, angle3)
    return [round(angle1*config.stepsPerDegree), round(angle2*config.stepsPerDegree), round(angle3*config.stepsPerDegree)]

def move_steppers(steps):
    """Bresenham's line algorithm"""

    for i in range(len(steps)):
        if steps[i] >= 0:
            config.steppers[i+1]["dir"].value(0) # up
        else:
            config.steppers[i+1]["dir"].value(1) # down


    steps = [abs(s) for s in steps]
    max_steps = max(steps)

    errors = [0,0,0]

    for _ in range(max_steps):

        for i in range(3):
            errors[i] += steps[i]

            if errors[i] >= max_steps:
                config.steppers[i+1]["step"].value(0)
                errors[i] -= max_steps
            
            time.sleep_us(3000)
            config.steppers[i+1]["step"].value(1)
            time.sleep_us(3000)
            
def disable():
    for stepper in config.steppers:
        config.steppers[stepper]["enable"].value(1)

def enable():
    for stepper in config.steppers:
        config.steppers[stepper]["enable"].value(0)


if __name__ == "__main__":
    move_steppers(angles_to_steps(0, -60, -60))


