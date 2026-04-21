def has_three_equal(a: float, b: float, c: float, d: float, e: float) -> bool:
    lst = [a, b, c, d, e]
    for num in lst:
        if lst.count(num) >= 3:
            return True
    return False