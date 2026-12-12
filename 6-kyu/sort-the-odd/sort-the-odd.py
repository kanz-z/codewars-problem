def sort_array(arr):
    odd_sorted = sorted([i for i in arr if i%2==1])
    for i in range(len(arr)):
        if arr[i]%2==1:
            arr[i] = odd_sorted[0]
            odd_sorted.pop(0)
    return arr