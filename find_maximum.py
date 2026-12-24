
def findMaximum(nums):
    maximum = nums[0]

    for i in range(len(nums)):
        if nums[i] > maximum:
            maximum = nums[i]

    return maximum


# Main program
nums = [10, 25, 7, 40, 15]

result = findMaximum(nums)

print("Maximum Number:", result)
