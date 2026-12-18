# Reverse a negative integer

n = int(input("Enter a number: "))

rev = int(str(abs(n))[::-1])

print("Reverse:", -rev)