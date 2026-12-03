import math

def cylinder_volume(r, h):
    if type(r) not in (int, float) or type(h) not in (int, float):
        return "Error"

    if r < 0 or h < 0:
        return "Error"

    return math.pi * r ** 2 * h

