def compare_bmi(w1: float, h1: float, w2: float, h2: float) -> int:
    bmi1 = w1 / (h1 * h1)
    bmi2 = w2 / (h2 * h2)
    if bmi1 > bmi2:
        return 1  
    elif bmi2 > bmi1:
        return 2  
    else:
        return 0  