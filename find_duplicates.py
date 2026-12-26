def find_duplicates(nums):
    seen = set()
    reported = set()
    duplicates = []
    for n in nums:
        if n in seen and n not in reported:
            duplicates.append(n)
            reported.add(n)
        seen.add(n)
    return duplicates

nums = [4, 7, 1, 4, 9, 7, 3, 4]
print("Duplicates:", find_duplicates(nums))