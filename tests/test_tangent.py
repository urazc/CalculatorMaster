import math
import pytest
from operations.tangent import tangent


def test_initial():
    assert True


def test_tangent_of_quarter_pi():
    # The angle is in radians.
    assert tangent(math.pi / 4) == pytest.approx(1)

def test_invalid_input():
    assert tangent("x") == "Error"

