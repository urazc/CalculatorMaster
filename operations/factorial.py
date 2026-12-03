def factorial(n):
    if type(n) is not int:
        return "Error"
    if n < 0:
        return "Error"
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
