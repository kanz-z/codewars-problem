def multi_table(number):
    return ''.join([f"{i} * {number} = {i*number}\n" for i in range(1, 10)]) + f"10 * {number} = {10*number}"