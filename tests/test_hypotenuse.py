import pytest
from operations.hypotenuse import hypotenuse


def test_initial():
    assert True


def test_hypotenuse_of_three_four_triangle():
    # A right triangle with sides 3 and 4 has hypotenuse 5.
    assert hypotenuse(3, 4) == pytest.approx(5)
