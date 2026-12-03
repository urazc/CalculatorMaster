import math

def lcm(a, b):
    if type(a) is not int:
        return "Error"
    if type(b) is not int:
        return "Error"
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // math.gcd(a, b)
