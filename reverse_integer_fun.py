# Reverse integer using function

def reverseInteger(x: int) -> int:
    sign = -1 if x < 0 else 1

    rev = int(str(abs(x))[::-1]) * sign

    if rev < -2**31 or rev > 2**31 - 1:
        return 0

    return rev


print(reverseInteger(123))
print(reverseInteger(-123))
print(reverseInteger(120))
print(reverseInteger(1534236469))