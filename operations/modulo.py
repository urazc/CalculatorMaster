def modulo(a, b):
    acccepted_types = (int, float)
    if type(a) in acccepted_types and type(b) in acccepted_types:
        if a>= 0 and b>0:
            return a % b
    return "Error"
