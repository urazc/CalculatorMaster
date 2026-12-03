import math
def combination(n, r):
        if type(n) in (int,float) and type(r) in (int,float) and n > 0 and r > 0:
                return math.factorial(n) // (math.factorial(r) * math.factorial(n-r)) 
        return "Error"
