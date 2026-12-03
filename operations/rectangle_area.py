import math

def rectangle_area(a, b):
    if type(a) not in (int, float):
        return "Error"
    if type(a) is float and not math.isfinite(a):
        return "Error"
    if type(b) not in (int, float):
        return "Error"
    if type(b) is float and not math.isfinite(b):
        return "Error"
    if a < 0 or b < 0:
        return "Error"
    return a * b
