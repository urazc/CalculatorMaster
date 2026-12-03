import pytest
from operations.degrees_to_radians import degrees_to_radians

def test_degrees_to_radians_simple():
	assert degrees_to_radians(1) == 0.017453292519943295

def test_degrees_to_radians_zero():
	assert degrees_to_radians(0) == 0
