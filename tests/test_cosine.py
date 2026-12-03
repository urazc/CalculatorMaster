import math
import pytest
from operations.cosine import cosine


def test_initial():
    assert True


def test_cosine_of_pi():
    # The angle is in radians.
    assert cosine(math.pi) == pytest.approx(-1)

def test_input_handling():
    # Non-numeric input is rejected
    assert cosine("a") == "Error"
    # Infinity is rejected
    assert cosine(math.inf) == "Error"
    # NaN is rejected
    assert cosine(math.nan) == "Error"