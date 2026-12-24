
from typing import List

def duplicateZeros(arr: List[int]) -> List[int]:
    result = []

    for num in arr:
        result.append(num)

        if num == 0:
            result.append(0)

    return result[:len(arr)]


# Example
arr = [1, 0, 2, 3, 0, 4, 5, 0]

print(duplicateZeros(arr))
