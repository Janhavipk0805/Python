
def containsDuplicate(nums):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j]:
                return True

    return False


# Main program
nums = [1, 2, 3, 1]

result = containsDuplicate(nums)

print("Output:", result)
