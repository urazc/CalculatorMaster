from operations.lcm import lcm


def test_initial():
    assert True


def test_lcm_of_two_integers():
    # 24 is the smallest positive multiple of both 6 and 8.
    assert lcm(6, 8) == 24
