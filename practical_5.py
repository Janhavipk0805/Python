
# Food Order Management System

import threading

# Create FoodOrder class
class FoodOrder:

    # Constructor
    def __init__(self, oid, food, quantity, stock):
        self.oid = oid
        self.food = food
        self.quantity = quantity
        self.stock = stock

    # Place order method
    def place_order(self):
        print("\n--- Food Order Processing ---")
        print("Food order placed successfully!")

    # Update stock method
    def update_stock(self):
        print("\n--- Stock Update ---")
        self.stock = self.stock - self.quantity
        print("Food stock updated successfully!")

    # Display order method
    def display_order(self):
        print("\n--- Food Order Details ---")
        print("Order ID:", self.oid)
        print("Food Name:", self.food)
        print("Quantity:", self.quantity)
        print("Available Plates:", self.stock)


try:
    # Accept order details
    oid = input("Enter Order ID: ")

    if not oid.isdigit():
        raise ValueError("Order ID must be numeric!")

    food = input("Enter Food Name: ")

    if food.strip() == "":
        raise ValueError("Food Name cannot be empty!")

    quantity = int(input("Enter Quantity: "))
    stock = int(input("Enter Available Plates: "))

    # Validate quantity and stock
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero!")

    if stock < 0:
        raise ValueError("Stock cannot be negative!")

    if quantity > stock:
        raise ValueError("Not enough food available!")

    # Create object
    obj = FoodOrder(oid, food, quantity, stock)

    # Create threads
    t1 = threading.Thread(target=obj.place_order)
    t2 = threading.Thread(target=obj.update_stock)

    # Start order thread
    t1.start()
    t1.join()

    # Start stock thread
    t2.start()
    t2.join()

    # Display final details
    obj.display_order()

except ValueError as e:
    print("Error:", e)

except Exception:
    print("Something went wrong!")
