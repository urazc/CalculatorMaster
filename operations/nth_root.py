import math

def nth_root(a, n):
    if type(a) not in (int, float):
        return "Error"
    if type(a) is float and not math.isfinite(a):
        return "Error"
    if type(n) is not int:
        return "Error"
    if n <= 0:
        return "Error"
    if a < 0 and n % 2 == 0:
        return "Error"
    if a < 0 and n % 2 == 1:
        return -((-a) ** (1 / n))
    return a ** (1 / n)
