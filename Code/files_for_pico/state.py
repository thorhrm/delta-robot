#Robot's current state

#Current motor angles in degrees
currentAngles =  [0.0,0.0,0.0]

def update_angles_state(newAngles:list):
    for i in range(len(currentAngles)):
        currentAngles[i] = newAngles[i]
