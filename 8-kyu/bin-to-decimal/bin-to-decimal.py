def bin_to_decimal(inp):
    return sum([2 ** int(x) for x in range(len(inp)) if inp[::-1][x] == "1"])