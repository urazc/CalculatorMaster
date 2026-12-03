def cube_root(a):
    # Checks that the value entered is an accepted value
    if type(a) in (int, float):
        if a < 0:
            return -((-a) ** (1 / 3))
        return a ** (1 / 3)
    # Returns an error message if the value is not 
    else:
        return "Error"