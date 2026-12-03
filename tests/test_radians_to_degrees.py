import math
import pytest
from operations.radians_to_degrees import radians_to_degrees


def test_initial():
    assert True


def test_pi_radians_to_degrees():
    # Pi radians is equal to 180 degrees.
    assert radians_to_degrees(math.pi) == pytest.approx(180)
