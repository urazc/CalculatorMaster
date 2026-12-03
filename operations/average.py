import math

def average(a, b):
    if type(a) not in (int, float):
        return "Error"
    if type(a) is float and not math.isfinite(a):
        return "Error"
    if type(b) not in (int, float):
        return "Error"
    if type(b) is float and not math.isfinite(b):
        return "Error"
    return (a + b) / 2
