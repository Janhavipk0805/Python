def two_sum(nums, target):
    index_of = {}
    for i, x in enumerate(nums):
        partner = target - x
        if partner in index_of:
            return index_of[partner], i
        index_of[x] = i
    return None

print(two_sum([2, 7, 11, 15], 9))
print(two_sum([3, 2, 4], 6))