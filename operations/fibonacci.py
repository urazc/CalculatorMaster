def fibonacci(n):
    if type(n) is not int:
        return "Error"
    if n < 0:
        return "Error"
    if n <= 0:
        return 0 # returns 0 if n is less than or equal to 0

    sequence = []

    a = 1
    b = 1

    for _ in range(n):
        sequence.append(a) # adds onto the end of the list

        temp_a = a

        a = b
        b = temp_a + b

    return sequence