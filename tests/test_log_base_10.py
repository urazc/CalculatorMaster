import pytest
from operations.log_base_10 import log_base_10

def test_log_base_10():
	assert log_base_10(100) == 2 #check log 10 of a positive integer
	assert a > 0 #checks input is positive
	assert log_base10(0.5) == pytest.approx(math.log(0.5, 10)) #checks log 10 of a of a positive decimal
