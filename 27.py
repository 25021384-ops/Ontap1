def quadratic_roots_count(a: float, b: float, c: float):
    if a == 0 and b == 0 and c == 0:
        return float('inf')
    if a == 0 and b != 0:
        return 1
    if a == 0 and b == 0 and c != 0:
        return 0
    d = b**2 - 4*a*c
    if d > 0:
        return 2
    elif d == 0:
        return 1
    else:
        return 0