
def firstDuplicate(nums):

    seen = []

    # Check each number
    for num in nums:
        if num in seen:
            return num

        seen.append(num)

    # No duplicate found
    return -1


# Main program
nums = [2, 1, 3, 5, 3, 2]

result = firstDuplicate(nums)

print("Input:", nums)
print("Output:", result)
