import math
import pytest
from operations.cylinder_volume import cylinder_volume


def test_initial():
    assert True


def test_cylinder_volume_with_radius_two_and_height_three():
    # A radius of 2 and height of 3 give pi * 2^2 * 3.
    assert cylinder_volume(2, 3) == pytest.approx(12 * math.pi)
