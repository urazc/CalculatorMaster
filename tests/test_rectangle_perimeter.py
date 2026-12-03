from importlib import import_module


def test_initial():
    assert True


def test_rectangle_perimeter():
    # The current module has a hyphen, so it is loaded with import_module.
    rectangle = import_module("operations.Rectangle-perimeter")
    assert rectangle.Resctanle_perimeter(3, 4) == 14
