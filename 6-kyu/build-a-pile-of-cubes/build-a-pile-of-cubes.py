def find_nb(m):
    i = 1
    while m > 0:
        m -= i ** 3
        i += 1
    return i-1 if m == 0 else -1