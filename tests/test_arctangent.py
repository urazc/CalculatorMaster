import math
import pytest
from operations.arctangent import arctangent


def test_initial():
    assert True


def test_arctangent_of_one():
    # The result is in radians: tan(pi / 4) is one.
    assert arctangent(1) == pytest.approx(math.pi / 4)
