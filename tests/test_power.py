import pytest
from operations.power import power

def test_power():
	# Check raising an integer to an integer
	assert power(4,5) == 1024

def test_decimal_power():
	# Check rasing a decimal to a decimal
	assert power(4.2,2.6) == pytest.approx(41.73)

def test_zero_power():
	# Check raising a number to the power of zero
	assert power(12,0) == 1
