def factorial(n):
    if n < 0 or n > 12:
        raise ValueError()
​
    result = 1
    for i in range(1, n + 1):
        result *= i
​
    return result