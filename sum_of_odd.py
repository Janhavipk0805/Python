def sumOfOdd(n):
    total = 0

    for i in range(n):
        total = total + (2 * i + 1)

    return total


n = int(input("Enter n: "))
print("Sum =", sumOfOdd(n))