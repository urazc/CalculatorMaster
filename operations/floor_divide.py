def floor_divide(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)) or b == 0:
       return "Error"
    else: return a // b
