from operations.factorial import factorial


def test_initial():
    assert True


def test_factorial_of_five():
    # 5! = 5 * 4 * 3 * 2 * 1.
    assert factorial(5) == 120

def test_invalid_input():
    # testing for non-numeric input and values less than 0
    assert factorial("x") == "Error"
    assert factorial(-1) == "Error"
