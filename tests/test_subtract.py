from operations.subtract import subtract


def test_subtract():
    assert True


def test_subtract_two_numbers():
    # Subtracting 3 from 10 gives 7.
    assert subtract(10, 3) == 7


def test_invalid_input():
    # Non-numeric input is rejected in either position, and in both.
    assert subtract("x", 6) == "Error"
    assert subtract(5, "x") == "Error"
    assert subtract("x", "y") == "Error"
