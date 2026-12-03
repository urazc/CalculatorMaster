import math

def cosine(a):
    if type(a) not in (int, float):
        return "Error"
    if type(a) is float and not math.isfinite(a):
        return "Error"
    return math.cos(a)
