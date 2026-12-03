import math

def triangle_area(b, h):
	#area of a triangle is half the base multiplied by the height
	if type(b) not in (int, float):
	    return "Error"
	if type(b) is float and not math.isfinite(b):
	    return "Error"
	if type(h) not in (int, float):
	    return "Error"
	if type(h) is float and not math.isfinite(h):
	    return "Error"
	if b < 0 or h < 0:
	    return "Error"
	return (0.5*b*h)
