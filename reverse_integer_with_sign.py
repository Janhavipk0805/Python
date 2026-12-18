# Reverse integer with sign

n = int(input("Enter a number: "))

sign = -1 if n < 0 else 1

rev = int(str(abs(n))[::-1]) * sign

print("Reverse:", rev)