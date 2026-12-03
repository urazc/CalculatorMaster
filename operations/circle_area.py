import math

def circle_area(r):
    if type(r) not in (int, float):
        return "Error"
    if type(r) is float and not math.isfinite(r):
        return "Error"
    if r < 0:
        return "Error"
    return math.pi * r ** 2
