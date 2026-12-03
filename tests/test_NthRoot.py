import pytest
from operations.nth_root import nth_root


def test_initial():
	assert True


def test_fourth_root_of_81():
    # The fourth power of 3 is 81.
    assert nth_root(81, 4) == pytest.approx(3)

def test_invalid_input():
	assert nth_root(5, "x") == "Error"
	assert nth_root("thing", 10) == "Error"
	assert nth_root("i", "j") == "Error"
	assert nth_root("y", "x") == "Error"
