def sumOfEven(n):
    total = 0

    for i in range(1, n + 1):
        total = total + 2 * i

    return total


n = int(input("Enter n: "))
print("Sum =", sumOfEven(n))