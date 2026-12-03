from operations.divide import divide


def test_initial():
    assert True


def test_divide_two_numbers():
    # 12 divided by 4 is 3.
    assert divide(12, 4) == 3
