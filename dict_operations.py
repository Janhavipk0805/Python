car = {"brand": "Toyota", "model": "Camry", "year": 2022, "color": "blue"}

# Remove a key
car.pop("color")
print(car)

# Get all key-value pairs
print(car.items())

# Check key existence
print("'brand' exists:", "brand" in car)
print("'color' exists:", "color" in car)