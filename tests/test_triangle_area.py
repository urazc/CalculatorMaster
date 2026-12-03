import pytest
from operations.triangle_area import triangle_area


def test_initial():
	assert True


def test_triangle_area():
    # Half of a base of 10 multiplied by a height of 4 is 20.
    assert triangle_area(10, 4) == pytest.approx(20)
