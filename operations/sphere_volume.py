import math

def sphere_volume(r):
        if type(r) not in (int, float):
            return "Error"
        if type(r) is float and not math.isfinite(r):
            return "Error"
        if r < 0:
            return "Error"
        return (4/3) * math.pi *r**3


