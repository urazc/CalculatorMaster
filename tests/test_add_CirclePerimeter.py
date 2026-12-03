from operations import circle_perimeter

def test_circle_perimeter():
    assert circle_perimeter.circle_perimeter(4) == 25.13272

def test_invalid_input():
    assert circle_perimeter.circle_perimeter(-1) == "Error"