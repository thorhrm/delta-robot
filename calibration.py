import steppers
import state
import time

def calibrate_steppers():
    """Let the steppers fall to the bottom and reset the location"""
    steppers.disable()
    time.sleep(0.1)
    state.update_angles_state([90.0, 90.0, 90.0])
    steppers.enable()
