import math

def arccosine(a):
	if type(a) in (int, float):
		if a >= 0 and a < (2 * 3.142):
			return math.acos(a)

	return "Error"
