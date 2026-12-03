from importlib import import_module

def test_initial():
    assert True


def test_rectangle_perimeter():
    # The current module has a hyphen, so it is loaded with import_module.
    rectangle = import_module("operations.Rectangle-perimeter")
    assert rectangle.Rectangle_perimeter(3, 4) == 14

def test_invalid_input():
    assert add("x", 6) == "Error"
    assert add(5, "x") == "Error"
    assert add("x", "y") == "Error"

