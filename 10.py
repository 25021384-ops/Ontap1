def get_grade(s: float) -> str:
    if s >= 9:
        return "A+"
    elif s >= 8.5:
        return "A"
    elif s >= 8:
        return "B+"
    elif s >= 7:
        return "B"
    else:
        return "E"