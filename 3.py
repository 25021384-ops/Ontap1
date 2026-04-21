def is_triangle(x1: float, y1: float, x2: float, y2: float, x3: float, y3: float) -> bool:
    area_doubled = x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)
    return area_doubled != 0