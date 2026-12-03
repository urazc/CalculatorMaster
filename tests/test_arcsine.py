import pytest
import math
from operations.arcsine import arcsine
def test_initial():
	#Check conversion of float to radians using arcsine
	assert arcsine(1)==math.pi/2
