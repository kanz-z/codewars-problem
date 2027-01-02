def gimme(m):
    return next(m.index(i) for i in m if i not in (max(m), min(m)))
    