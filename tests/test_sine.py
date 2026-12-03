import math
import pytest
from operations.sine import sine


def test_initial():
    assert True


def test_sine_of_half_pi():
    # The angle is in radians.
    assert sine(math.pi / 2) == pytest.approx(1)
