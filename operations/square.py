import math

def square(number1):
    if type(number1) not in (int, float):
        return "Error"
    if type(number1) is float and not math.isfinite(number1):
        return "Error"
    return number1 * number1
