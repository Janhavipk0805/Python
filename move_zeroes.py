
def moveZeroes(nums):

    pos = 0

    # Move non-zero numbers forward
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[pos] = nums[i]
            pos += 1

    # Fill remaining positions with zeros
    while pos < len(nums):
        nums[pos] = 0
        pos += 1

    return nums


# Main program
nums = [0, 1, 0, 3, 12]

result = moveZeroes(nums)

print("Original Input: [0, 1, 0, 3, 12]")
print("Output:", result)
