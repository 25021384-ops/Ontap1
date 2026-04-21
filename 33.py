def compute(a: float, b: float, op: str) -> float:
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b == 0:
            raise ValueError("Không thể chia cho 0")
        return a / b
    else:
        raise ValueError("Toán tử không hợp lệ")