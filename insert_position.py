def insertAtPosition(arr, X, P):

    for i in range(len(arr)-1, P, -1):
        arr[i] = arr[i-1]

    arr[P] = X

    return arr


arr = [10, 20, 30, 40, 50]
X = 99
P = 2

print(insertAtPosition(arr, X, P))