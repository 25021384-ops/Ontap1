def shift_character(x: str, n: int) -> str:
    if x.islower():
        return chr((ord(x) - 97 + n) % 26 + 97)
    elif x.isupper():
        return chr((ord(x) - 65 + n) % 26 + 65)
    else:
        return x  