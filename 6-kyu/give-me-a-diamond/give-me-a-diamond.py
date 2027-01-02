def diamond(n):
    if n % 2 == 1 and n > 0:
        str = ''
        for i in range(1, n+1, 2):
            str += " " * ((n - i) // 2) + "*" * i + "\n"
        for i in range(n-2, 0, -2):
            str += " " * ((n - i) // 2) + "*" * i + "\n"
        return str
    return None