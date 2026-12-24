def Bubble_Sort(arr):

    n = len(arr)

    for i in range(n):

        for j in range(0, n-i-1):

            if arr[j] > arr[j+1]:

                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr


arr = []

elements = input("Enter array elements: ").split()

for i in elements:
    arr.append(int(i))

print("Array:", arr)
print("Bubble Sort's Sorted Array:", Bubble_Sort(arr))