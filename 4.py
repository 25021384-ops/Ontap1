def solve_quadratic(a: float, b: float, c: float) -> list:
    if a == 0:
        if b != 0:
            return [-c / b]
        else:
            return [] 
    d = b**2 - 4*a*c
    if d < 0:
        return []
    elif d == 0:
        return [-b / (2*a)]
    else:
        r1 = (-b - d**0.5) / (2*a)
        r2 = (-b + d**0.5) / (2*a)
        return sorted([r1, r2])