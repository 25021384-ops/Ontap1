def compare_birthdates(d1: int, m1: int, y1: int, d2: int, m2: int, y2: int) -> int:
    date1 = (y1, m1, d1)
    date2 = (y2, m2, d2)
    if date1 < date2:
        return 1  
    elif date1 > date2:
        return 2  
    else:
        return 0  