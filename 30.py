def detect_number_type(s: str) -> str:
    if not s:
        return 'neither'
    check_s = s[1:] if s[0] in ['+', '-'] else s
    if not check_s:
        return 'neither'
    if check_s.isdigit():
        return 'int'
    parts = check_s.split('.')
    if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
        return 'float'
    return 'neither'