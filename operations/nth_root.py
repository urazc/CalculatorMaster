def nth_root(a, n):
    if a < 0 and n % 2 == 1:
        return -((-a) ** (1 / n))
    return a ** (1 / n)
