
def isPrime(n):

    # Numbers less than or equal to 1 are not prime
    if n <= 1:
        return False

    # Check divisibility
    for i in range(2, n):
        if n % i == 0:
            return False

    return True


# Main program
n = 7

result = isPrime(n)

print("Input:", n)
print("Output:", result)
