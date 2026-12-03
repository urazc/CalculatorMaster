import math

def hypotenuse(a, b):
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
    return math.sqrt(a ** 2 + b ** 2)
