import math

def permutation(n, r):
    if type(n) is not int:
        return "Error"
    if type(r) is not int:
        return "Error"
    if n < 0 or r < 0 or r > n:
        return "Error"
    return math.factorial(n) // math.factorial(n - r)
