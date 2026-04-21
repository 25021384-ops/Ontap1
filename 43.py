def heron_area(a: float, b: float, c: float) -> float:
    if not (a > 0 and b > 0 and c > 0 and (a + b > c) and (a + c > b) and (b + c > a)):
        raise ValueError("Ba cạnh không thể tạo thành tam giác")
    p = (a + b + c) / 2
    return (p * (p - a) * (p - b) * (p - c)) ** 0.5