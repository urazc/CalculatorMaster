import math

def natural_log(a):
	if type(a) not in (int, float):
	    return "Error"
	if type(a) is float and not math.isfinite(a):
	    return "Error"
	if a <= 0:
	    return "Error"
	return math.log(a)
