import pytest
from operations.square_root import square_root


def test_initial():
    assert True


def test_square_root_of_nine():
    # The square root of 9 is 3.
    assert square_root(9) == pytest.approx(3)
