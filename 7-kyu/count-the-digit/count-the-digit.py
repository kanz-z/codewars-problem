def nb_dig(n, d):
    arr = []
    count = 0
    for i in range(n+1):
        arr.append(i**2)
    for i in arr:
        for j in str(i):
            if int(j) == d:
                count += 1
    return count