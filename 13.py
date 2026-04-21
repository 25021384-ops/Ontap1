def sum_of_squares(n: int) -> int:
    if n <= 0:
        return 0
    return sum(i ** 2 for i in range(1, n + 1))