
def findLargest(nums):

    # Assume first number is largest
    largest = nums[0]

    # Check all numbers
    for num in nums:
        if num > largest:
            largest = num

    return largest


# Main program
nums = [10, 25, 7, 40, 15]

result = findLargest(nums)

print("Input:", nums)
print("Output:", result)
