def rightShift(arr, K):

    if K >= len(arr):
        return [0] * len(arr)

    for i in range(len(arr)-1, K-1, -1):
        arr[i] = arr[i-K]

    for i in range(K):
        arr[i] = 0

    return arr


arr = [10, 20, 30, 40, 50]
K = 2

print(rightShift(arr, K))