def expanded_form(num):
    arr = [i for i in str(num)[::-1]]
    for i in range(1, len(arr)):
        arr[i] += '0' * i
    res = [i for i in arr if i[0] != '0'][::-1]
    return " + ".join(res)