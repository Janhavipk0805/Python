
def groupAnagrams(strs):
    groups = {}

    for word in strs:
        key = ''.join(sorted(word))

        if key not in groups:
            groups[key] = []

        groups[key].append(word)

    result = []

    for group in groups.values():
        result.append(sorted(group))

    return sorted(result)


# Main program
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]

result = groupAnagrams(strs)

print("Output:", result)
