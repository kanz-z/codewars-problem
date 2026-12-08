def count_smileys(arr):
    count = 0
    for i in arr:
        if (i[0] in ':;' and i[-1] in ')D' and (len(i) == 2 or i[1] in '-~')):
            count += 1
    return count