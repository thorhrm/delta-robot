#Forward and inverse kinematics, only math
#P=(x,y,z) -> (alpha, sigma, beta))
#Upper arm y=L*cos(alpha) z= L*sin(alpha)
#https://www.scribd.com/document/364956123/delta-robot-kinematics

import config
from math import *


SQRT3  = sqrt(3.0)
SIN30  = 0.5
TAN30  = 1.0 / SQRT3
TAN60  = SQRT3
COS120 = -0.5
SIN120 = SQRT3 / 2.0

BASE_INRADIUS = config.baseSide/2.0 * TAN30
EFFECTOR_INRADIUS = config.endEffectorSide/2.0 *TAN30


def calc_one_arm(x, y, z):
    """Angle of the arm, in the YZ plane, None if can't reach"""
    shoulder_y = -BASE_INRADIUS
    wrist_y = y - EFFECTOR_INRADIUS

    line_offset = (x**2 + wrist_y**2 + z**2 + config.bicepLen**2 - config.forearmLen**2 - shoulder_y**2) / (2.0 * z)
    line_slope = (shoulder_y - wrist_y) / z

    discriminant = config.bicepLen**2 * (1.0 + line_slope**2) - (line_offset + line_slope * shoulder_y)**2

    if discriminant < 0:
        return None

    elbow_y = (shoulder_y - line_offset * line_slope - sqrt(discriminant)) / (1.0 + line_slope**2)

    elbow_z = line_offset + line_slope * elbow_y

    angle = degrees(atan2(-elbow_z, shoulder_y - elbow_y))

    return angle

def inverse_kinematics(x, y, z):
    """(x,y,z) -> (angle1, angle2, angle3), in degrees, returns None if unreachable"""
    angle1 = calc_one_arm(x, y, z)
    angle2 = calc_one_arm(x*COS120 + y*SIN120, y*COS120 - x*SIN120, z)
    angle3 = calc_one_arm(x*COS120 - y*SIN120, y*COS120 + x*SIN120, z)
    
    
    if None in (angle1, angle2, angle3):
        return None 
    
    print(angle1, angle2, angle3)
    return angle1, angle2, angle3




