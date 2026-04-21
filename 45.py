def count_valid_k(n: int) -> int:
    count = 0
    limit = (n - 1) / 2
    for k in range(1, n):
        if k > limit:
            count += 1
    return count