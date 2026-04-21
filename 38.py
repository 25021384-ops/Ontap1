def draw_rectangle(n: int, m: int) -> str:
    return '\n'.join('"' * m for _ in range(n))