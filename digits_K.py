def countFreq(n: int, k: int) -> list[int]:
    s = str(n)
    result = []

    for i in sorted(set(s)):
        if s.count(i) >= k:
            result.append(int(i))

    return result


n = int(input("Enter a number: "))
k = int(input("Enter frequency: "))

print(countFreq(n, k))