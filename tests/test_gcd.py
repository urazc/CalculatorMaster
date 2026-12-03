from operations.gcd import gcd


def test_initial():
    assert True


def test_gcd_of_two_integers():
    # 6 is the greatest number that divides both 18 and 24.
    assert gcd(18, 24) == 6
