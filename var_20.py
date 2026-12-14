import math

number = 144
base = 2
exponent = 10

print("Square root:", math.sqrt(number))
print("Power:", math.pow(base, exponent))
print("Factorial:", math.factorial(5))
print("Ceiling:", math.ceil(12.7))
print("Floor:", math.floor(12.7))
print("Absolute:", math.fabs(-25))
print("GCD:", math.gcd(24, 36))
print("LCM:", math.lcm(12, 18))

print("\nComparison:")
print("math.pow():", math.pow(2, 10))
print("** operator:", 2 ** 10)

print("Type of math.pow():", type(math.pow(2, 10)))
print("Type of **:", type(2 ** 10))