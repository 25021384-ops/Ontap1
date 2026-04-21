def point_in_quadrilateral(quad: list, p: tuple) -> bool:
    x, y = p
    inside = False
    j = 3
    for i in range(4):
        xi, yi = quad[i]
        xj, yj = quad[j]
        cross_product = (y - yi) * (xj - xi) - (x - xi) * (yj - yi)
        if abs(cross_product) < 1e-9:
            if min(xi, xj) <= x <= max(xi, xj) and min(yi, yj) <= y <= max(yi, yj):
                return True 
        intersect = ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi) + xi)
        if intersect:
            inside = not inside
        j = i 
    return inside