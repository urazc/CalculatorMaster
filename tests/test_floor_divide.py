
import pytest
from operations.floor_divide import floor_divide


def test_positive_numbers():
    # Test positive numbers.
    assert floor_divide(10, 3) == 3


def test_exact_division():
    # Test division without a remainder.
    assert floor_divide(10, 2) == 5


def test_negative_numbers():
    # Test floor division with negative numbers.
    assert floor_divide(-10, 3) == -4
    assert floor_divide(10, -3) == -4
    assert floor_divide(-10, -3) == 3


def test_decimal_numbers():
    # Test decimal numbers.
    assert floor_divide(7.5, 2.0) == pytest.approx(3.0)


def test_zero():
    # Test zero divided by a positive number.
    assert floor_divide(0, 5) == 0

def test_invalid_input():
    #Test non-numeric input is rejected in either position
    assert floor_divide("a", 5) == "Error"
    assert floor_divide(5, "a") == "Error"
    assert floor_divide("a", "b") == "Error"
