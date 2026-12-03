import pytest
from operations.percentage import percentage


def test_initial():
    assert True


def test_percentage_of_whole():
    # The lab defines percentage(a, b) as a / b * 100.
    assert percentage(20, 200) == pytest.approx(10)
