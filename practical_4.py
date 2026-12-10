
# Library Book Management System

import threading

# Create Book class
class Book:

    # Constructor
    def __init__(self, bid, name, required, stock):
        self.bid = bid
        self.name = name
        self.required = required
        self.stock = stock

    # Method to issue book
    def issue_book(self):
        print("\n--- Book Issue ---")
        print("Book issued successfully!")

    # Method to update stock
    def update_stock(self):
        print("\n--- Stock Update ---")
        self.stock = self.stock - self.required
        print("Book stock updated!")

    # Method to display details
    def display_book(self):
        print("\n--- Book Details ---")
        print("Book ID:", self.bid)
        print("Book Name:", self.name)
        print("Issued Copies:", self.required)
        print("Available Copies:", self.stock)


try:
    # Accept book details
    bid = input("Enter Book ID: ")

    if not bid.isdigit():
        raise ValueError("Book ID must be numeric!")

    name = input("Enter Book Name: ")

    if name.strip() == "":
        raise ValueError("Book Name cannot be empty!")

    required = int(input("Enter Required Copies: "))
    stock = int(input("Enter Available Copies: "))

    # Validate copies
    if required <= 0:
        raise ValueError("Required copies must be greater than zero!")

    if stock < 0:
        raise ValueError("Stock cannot be negative!")

    if required > stock:
        raise ValueError("Not enough books available!")

    # Create object
    b = Book(bid, name, required, stock)

    # Create threads
    t1 = threading.Thread(target=b.issue_book)
    t2 = threading.Thread(target=b.update_stock)

    # Start threads
    t1.start()
    t1.join()

    t2.start()
    t2.join()

    # Display updated details
    b.display_book()

except ValueError as e:
    print("Error:", e)

except Exception:
    print("Something went wrong!")
