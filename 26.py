def are_collinear(x1: float, y1: float, x2: float, y2: float, x3: float, y3: float) -> bool:
    cross_product = x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)
    epsilon = 1e-9
    return abs(cross_product) < epsilon