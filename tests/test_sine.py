import pytest
from operations.sine import sine


def test_sine():
    assert sine(3) == pytest.approx(0.14112)