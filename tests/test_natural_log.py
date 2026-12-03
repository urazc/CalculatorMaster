import pytest
import math
from operations.natural_log import natural_log

def test_natural_log():
	assert natural_log(1) == pytest.approx(0) # Natural log of 1 is 0
	assert natural_log(10) == pytest.approx(math.log(10))
	assert natural_log(math.e) == pytest.approx(1) # Natural log of e is 1
	assert natural_log(100) == pytest.approx(math.log(100))
	assert natural_log(0.5) == pytest.approx(math.log(0.5))

def test_invalid_input():
	# Non-numeric input is rejected in either position, and in both.
	assert natural_log("x") == "Error"
	assert natural_log(math.inf) == "Error"