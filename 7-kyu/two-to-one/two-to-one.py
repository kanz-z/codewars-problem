def longest(a1, a2):
    arr = list(set(list(a1+a2)))
    convertion = sorted([ord(x) for x in arr])
    reverse = [chr(x) for x in convertion]
    return ''.join(reverse)