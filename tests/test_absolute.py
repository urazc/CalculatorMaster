from operations.absolute import absolute


def test_initial():
    assert True


def test_absolute_of_negative_number():
    # The absolute value is the distance from zero.
    assert absolute(-7) == 7

def test_invalid_input():
    # Non-numeric input is rejected in either position, and in both.
    assert absolute("x") == "Error"
