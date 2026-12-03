import math

def arcsine(a):
    if type(a) not in (int, float):
        return "Error"
    if type(a) is float and not math.isfinite(a):
        return "Error"
    if a < -1 or a > 1:
        return "Error"
    return math.asin(a)
