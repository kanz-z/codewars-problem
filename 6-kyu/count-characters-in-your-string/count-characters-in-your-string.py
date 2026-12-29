def count(s):
    daftar = {}
    for i in s:
        if i not in list(daftar.keys()):
            daftar[i] = 1
        else:
            daftar[i] += 1
    return daftar