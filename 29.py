def is_one_product_of_others(a: float, b: float, c: float) -> bool:
    return (a == b * c) or (b == a * c) or (c == a * b)