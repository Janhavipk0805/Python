# Reverse integer with range checking

def reverseInteger(x: int) -> int:
    sign = -1 if x < 0 else 1

    rev = int(str(abs(x))[::-1]) * sign

    if rev < -2**31 or rev > 2**31 - 1:
        return 0

    return rev


n = int(input("Enter a number: "))

print(reverseInteger(n))