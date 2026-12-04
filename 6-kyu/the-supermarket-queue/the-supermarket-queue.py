def queue_time(customers, n):
    kasir = [0] * n
    count = 0
    while customers:
        for i in kasir:
            if i == 0 and customers:
                kasir[kasir.index(i)] += customers[0]
                customers.pop(0)
        if min(kasir) != 0 and customers:
            count += min(kasir)
            kasir = [x - min(kasir) for x in kasir]
        else:
            count += max(kasir)
    return count