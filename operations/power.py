import math

def power(number1, number2):
	if type(number1) not in (int, float):
	    return "Error"
	if type(number1) is float and not math.isfinite(number1):
	    return "Error"
	if type(number2) not in (int, float):
	    return "Error"
	if type(number2) is float and not math.isfinite(number2):
	    return "Error"
	if number1 == 0 and number2 < 0:
	    return "Error"
	if number1 < 0 and type(number2) is float and not number2.is_integer():
	    return "Error"
	return number1 ** number2
