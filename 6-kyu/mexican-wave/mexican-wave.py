def wave(people):
    hasil = []
    for i in range(len(people)):
        if people[i] != ' ':
            char = people[:i] + people[i].upper() + people[i+1:]
            hasil.append(char)
    return hasil