def linear_search(arr,key):
    for i in range(len(arr)):
        if arr[i]== key:
            return i
    return -1
arr = []
for x in input("Enter array elements:").split():
    arr.append(int(x))

key = int(input("Enter element to search:"))

result = linear_search(arr,key)
if result ==-1:
    print("Element not found")
else:
    print("Element found at index:",result)