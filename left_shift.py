def leftShift(arr, K):

    if K >= len(arr):
        return [0] * len(arr)

    for i in range(len(arr)-K):
        arr[i] = arr[i+K]

    for i in range(len(arr)-K, len(arr)):
        arr[i] = 0

    return arr


arr = [10, 20, 30, 40, 50]
K = 2

print(leftShift(arr, K))