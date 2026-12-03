# Import cube implimentation
import pytest 
from operations.cube import cube

# Test 1
def test_int_cube():
    # Check that the function can do intiger cubing
    assert cube(3) == 27

# Test 2
def test_float_cube():
    # Check that the function can do float cubing.
    # as we are checking floats, will use pytest.approx.
    assert cube(2.7) == pytest.approx(19.683)

