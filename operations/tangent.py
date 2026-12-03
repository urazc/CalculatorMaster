import math

def tangent(a):
    if type(a) in (int,float) and math.isfinite(a):
       return math.tan(a)
    return "Error"

