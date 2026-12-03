import math

def log_base_10(a):
    #input validation, check if input is a number
    if type(a) in (int, float):
        #can't have a negative number and log base 10 of 0 is undefined
        if a <= 0:
            return "Error"
        else:
            return math.log(a, 10)
        
    return "Error"
