from operations.subtract import subtract


def test_subtract():
    assert True


def test_subtract_two_numbers():
    # Subtracting 3 from 10 gives 7.
    assert subtract(10, 3) == 7
