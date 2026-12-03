
def prime(n):
    if type(n) in (int, float):
        if n < 2:
            return False
        i = 2
        while i * i <= n:
            if n % i == 0:
                return False
            i += 1
        return True
    return "Error"
    
