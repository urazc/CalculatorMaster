from operations.rectangle_area import rectangle_area


def test_initial():
    assert True


def test_rectangle_area():
    # A rectangle with sides 3 and 4 has area 12.
    assert rectangle_area(3, 4) == 12
