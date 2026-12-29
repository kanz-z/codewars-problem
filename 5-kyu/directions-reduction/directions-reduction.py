def dir_reduc(arr):
    dict = {
        "NORTH": "SOUTH",
        "SOUTH": "NORTH",
        "WEST": "EAST",
        "EAST": "WEST"
    }
    daftar = []
    for i in arr:
        if daftar == [] or daftar[-1] != dict[i]:
            daftar.append(i)
        else:
            daftar.pop()
    return daftar
        