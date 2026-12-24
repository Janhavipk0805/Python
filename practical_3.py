
import threading

# Create Order class
class Order:

    # Constructor to initialize order details
    def __init__(self, oid, product, quantity, stock):
        self.oid = oid
        self.product = product
        self.quantity = quantity
        self.stock = stock

    # Method to place an order
    def place_order(self):
        print("\n--- Order Processing ---")

        if self.quantity <= 0:
            raise ValueError("Quantity must be greater than 0!")

        if self.quantity > self.stock:
            raise ValueError("Ordered quantity exceeds available stock!")

        print("Order placed successfully!")

    # Method to update stock
    def update_stock(self):
        print("\n--- Stock Update ---")
        self.stock = self.stock - self.quantity
        print("Stock updated successfully!")

    # Method to display order details
    def display_order(self):
        print("\n--- Order Details ---")
        print("Order ID:", self.oid)
        print("Product Name:", self.product)
        print("Quantity:", self.quantity)
        print("Available Stock:", self.stock)


try:
    # Accept order details
    oid = input("Enter Order ID: ")

    # Validate Order ID
    if not oid.isdigit():
        raise ValueError("Invalid Order ID! Enter numeric ID.")

    product = input("Enter Product Name: ")

    if product.strip() == "":
        raise ValueError("Product Name cannot be empty!")

    quantity = int(input("Enter Quantity: "))
    stock = int(input("Enter Available Stock: "))

    # Create Order object
    obj = Order(oid, product, quantity, stock)

    # Validate quantity and stock before starting threads
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0!")

    if stock < 0:
        raise ValueError("Stock cannot be negative!")

    if quantity > stock:
        raise ValueError("Ordered quantity exceeds available stock!")

    # Create order processing thread
    t1 = threading.Thread(target=obj.place_order)

    # Create stock update thread
    t2 = threading.Thread(target=obj.update_stock)

    # Start threads
    t1.start()
    t1.join()

    t2.start()
    t2.join()

    # Display final order details
    obj.display_order()

except ValueError as e:
    print("Error:", e)

except Exception:
    print("Error: Something went wrong!")
