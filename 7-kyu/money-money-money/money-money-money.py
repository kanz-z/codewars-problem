def calculate_years(principal, interest, tax, desired):
    y = 0
    while principal < desired:
        i = interest * principal
        t = i * tax
        principal = principal + i - t
        y += 1
    return y
​