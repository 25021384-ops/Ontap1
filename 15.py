def get_max_min(a: float, b: float, c: float) -> list:
    lst = [a, b, c]
    lst.sort()
    return [lst[-1], lst[0]]