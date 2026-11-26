#Robot's current state

#Current motor angles in degrees
currentAngles:list =  [90.0,90.0,90.0] 

#Current end-effector coordinates (mm)
currentPosition:dict = {
    "x": 0.0,
    "y": 0.0,
    "z": -230.0
}

def update_angles_state(newAngles:list):
    for i in range(len(currentAngles)):
        currentAngles[i] = newAngles[i]