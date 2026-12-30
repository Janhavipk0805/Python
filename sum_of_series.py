def sumOfSeries(n, a, d):
    total = 0

    for i in range(n):
        total = total + a + i * d

    return total


n = int(input("Enter number of terms: "))
a = int(input("Enter first term: "))
d = int(input("Enter common difference: "))

result = sumOfSeries(n, a, d)

print("Sum of Arithmetic Series =", result)