import pytest
from operations.cube_root import cube_root

def test_positiveCube():
    # Check the cube root function works for a positive integer
    assert cube_root(1000) == pytest.approx(10)

def test_negativeCube():
    # Check the cube root function works for a negative integer
    assert cube_root(-27) == pytest.approx(-3)

def test_initial():
    assert True
