def calculate_mod_expression(n: int) -> int:
    remainder = n % 3
    if remainder == 1:
        return 5 * n + 1
    elif remainder == 2:
        return 6 * n + 2
    else: 
        return 7 * n + 3