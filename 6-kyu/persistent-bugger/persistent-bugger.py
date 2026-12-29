from functools import reduce
​
def persistence(n):
    arr = reduce(lambda acc, curr: acc * curr, map(int, str(n)))
    if len(str(n)) == 1:
        return 0
    return 1 + persistence(arr)
        