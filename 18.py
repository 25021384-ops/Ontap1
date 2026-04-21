def count_nonzero_digits_in_n(n: int) -> int:
    count = 0
    for digit in str(abs(n)):
        if digit != '0':
            count += 1
    return count