import pytest
import math
from operations.degrees_to_radians import degrees_to_radians

def test_degrees_to_radians_simple():
	assert degrees_to_radians(1) == 0.017453292519943295

def test_degrees_to_radians_zero():
	assert degrees_to_radians(0) == 0

def test_degrees_to_radians_character():
	assert degrees_to_radians('a') == "Error"

def test_degrees_to_radians_string():
	assert degrees_to_radians("oom pah loo pah doo pah dee doo") == "Error"

def test_degrees_to_radians_boolean():
	assert degrees_to_radians(True) == "Error"

def test_degrees_to_radians_infinite():
	assert degrees_to_radians(math.inf) == "Error"
