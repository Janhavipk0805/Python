import math

base = 5
exponent = 3

a = math.pow(base, exponent)
b = base ** exponent

print("Using math.pow():", a)
print("Using ** operator:", b)

print("Type of math.pow():", type(a))
print("Type of ** operator:", type(b))