import math

number = 144
base, exponent = 2, 10

sqrt_result = math.sqrt(number)
pow_result  = math.pow(base, exponent)

print(f"Square root of {number}: {sqrt_result}")
print(f"{base} ^ {exponent} = {pow_result}")

# Comparison: math.pow() vs ** operator
print(f"\nmath.pow(2, 10) -> {math.pow(2, 10)} | type: {type(math.pow(2, 10))}")
print(f"2 ** 10         -> {2 ** 10}        | type: {type(2 ** 10)}")