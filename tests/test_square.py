from operations.square import square


def test_initial():
    assert True


def test_square_of_negative_number():
    # Multiplying two negative numbers gives a positive result.
    assert square(-5) == 25

def test_invalid_input():
    assert square("Nine") == "Error"
