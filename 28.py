def sum_halves(s: str) -> int:
    if len(s) != 6 or not s.isdigit():
        raise ValueError("Chuỗi đầu vào không hợp lệ.")
    return int(s[:3]) + int(s[3:])