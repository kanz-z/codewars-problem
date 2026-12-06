def duplicate_count(text):
    count = sorted(list(set(text.lower())))
    res = 0
    for i in count:
        if text.lower().count(i) >= 2:
            res += 1
    return res
     