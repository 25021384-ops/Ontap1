def to_lowercase_char(c: str) -> str:
    if len(c) != 1:
        raise ValueError("Đầu vào phải là đúng một ký tự")
    return c.lower()