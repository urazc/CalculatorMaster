from operations.is_prime import prime


def test_initial():
    assert True


def test_prime_for_prime_and_composite_numbers():
    # Check one prime number and one composite number.
    assert prime(7) is True
    assert prime(4.2) is False
    assert prime(9) is False
def test_invalid_input():
    # Non-numeric input is rejected.
    assert prime("x") == "Error"
