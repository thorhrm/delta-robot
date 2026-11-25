import config
import time

def angles_to_steps(angle1, angle2, angle3):
    return round(angle1*stepsPerDegree), round(angle2*stepsPerDegree), round(angle3*stepsPerDegree)

def move_steppers(steps):
    """Bresenham's line algorithm"""

    for i in range(steps):
        if steps[i] >= 0:
            config.steppers[i+1]["dir"].value(1) #Positive
        else:
            config.steppers[i+1]["dir"].value(0) #Negative


    steps = [abs(s) for s in steps]
    max_steps = max(steps)

    errors = [0,0,0]

    for _ in range(max_steps):

        for i in range(3):
            errors[i] += steps[i]

            if errors[i] >= max_steps:
                config.steppers[i+1]["step"].value(1)
                errors[i] -= max_steps
            
            time.sleep_us(10)
            config.steppers[i+1]["step"].value(0)
            time.sleep_us(100)
