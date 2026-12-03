from operations.lcm import lcm

def test_lcm():
    # Test valid inputs
    assert lcm(4, 6) == 12
    assert lcm(12, 18) == 36
    assert lcm(5, 10) == 10
    assert lcm(7, 3) == 21
    assert lcm(8, 12) == 24
    assert lcm(15, 20) == 60

def test_lcm_fail():
    # Test invalid inputs
    assert lcm("a", 6) == "Error"
    assert lcm(12, "b") == "Error"
    assert lcm("a", "b") == "Error"