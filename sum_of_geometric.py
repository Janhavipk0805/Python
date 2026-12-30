def sumOfGP(n, a, r):
    total = 0

    for i in range(n):
        total = total + a * (r ** i)

    return total


n = int(input("Enter n: "))
a = int(input("Enter first term: "))
r = int(input("Enter common ratio: "))

print("Sum =", sumOfGP(n, a, r))