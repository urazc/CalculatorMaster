import pytest
from operations.sphere_volume import sphere_volume

def test_sphere_volume():
	#tests whole numbers for radius
	assert sphere_volume(5) == pytest.approx(523.5987)
	assert sphere_volume(1) == pytest.approx(4.18879)
	assert sphere_volume(3) == pytest.approx(113.0973)

	#tests for 0
	assert sphere_volume(0) == 0

	#tests for decimal numbers
	assert sphere_volume(2.1) == pytest.approx(38.79239)
	assert sphere_volume(4.9) == pytest.approx(492.80698)
	assert sphere_volume(5.3) == pytest.approx(623.61452)

def test_invalid_input():
	# Non-numeric input is rejected
	assert sphere_volume('x') == "Error"
