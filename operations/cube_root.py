def cube_root(a):
    if a < 0:
        return -((-a) ** (1 / 3))
    return a ** (1 / 3)
