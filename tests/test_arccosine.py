import math
import pytest
from operations.arccosine import arccosine


def test_initial():
    assert True


def test_arccosine_of_zero():
    # The result is in radians: cos(pi / 2) is zero.
    assert arccosine(0) == pytest.approx(math.pi / 2)
