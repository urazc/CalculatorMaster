import math
def square_root(a):
    if type(a) not in (int, float):
        return "Error"
    if type(a) is float and not math.isfinite(a):
        return "Error"
    if a < 0:
        return "Error"
    result = math.sqrt(a)
    return result
