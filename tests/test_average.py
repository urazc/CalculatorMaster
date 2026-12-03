from operations.average import average


def test_initial():
    assert True


def test_average_of_two_numbers():
    # The mean of 4 and 10 is 7.
    assert average(4, 10) == 7
