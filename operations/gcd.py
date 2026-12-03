def gcd(a, b):
    if not(type(a)in(int,float) and type(b)in(int,float)):
        return "Error"
    if b == 0:
        return "Error"
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a
