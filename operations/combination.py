import math
def combination(n, r):
        if type(n) in (int, ) and type(r) in (int, ) and n >= 0 and r >= 0 and r <= n:
                return math.factorial(n) // (math.factorial(r) * math.factorial(n-r)) 
        return "Error"
