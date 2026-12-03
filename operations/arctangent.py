import math

def arctangent(a):
    if type(a) in (int, float):
        return math.atan(a)
    return "Error"
