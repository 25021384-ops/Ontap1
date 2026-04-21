def is_sum_of_n(x: int) -> bool:
    if x <= 0:
        return False   
    current_sum = 0
    n = 1
    while current_sum < x:
        current_sum += n
        if current_sum == x:
            return True
        n += 1     
    return False