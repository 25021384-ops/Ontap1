def is_right_triangle(a: float, b: float, c: float) -> bool:
    if a <= 0 or b <= 0 or c <= 0:
        return False
    if a + b <= c or a + c <= b or b + c <= a:
        return False
    sides = sorted([a, b, c])
    epsilon = 1e-9
    return abs(sides[0]**2 + sides[1]**2 - sides[2]**2) < epsilon