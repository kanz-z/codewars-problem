def solve(s):
    low_char = sum(1 for i in s if i == i.lower())
    up_char = sum(1 for i in s if i == i.upper())
    return s.lower() if low_char >= up_char else s.upper()