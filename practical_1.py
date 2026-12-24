# Movie Ticket Booking System

try:
    # Accept customer name
    name = input("Enter Customer Name: ")

    # Check customer name
    if name.strip() == "":
        raise ValueError("Customer name cannot be empty!")

    if name.strip().isdigit():
        raise ValueError("Customer name cannot contain only numbers!")

    # Accept number of tickets
    tickets = int(input("Enter Number of Tickets: "))

    # Check ticket quantity
    if tickets <= 0:
        raise ValueError("Number of tickets must be greater than 0!")

    # Accept ticket price
    price = float(input("Enter Ticket Price: "))

    # Check ticket price
    if price <= 0:
        raise ValueError("Ticket price must be greater than 0!")

    # Calculate total cost
    total = tickets * price

    # Display booking details
    print("\n--- Movie Ticket Booking ---")
    print("Customer Name:", name)
    print("Number of Tickets:", tickets)
    print("Ticket Price: Rs.", price)
    print("Total Cost: Rs.", total)

# Handle errors
except ValueError as e:
    print("Error:", e)

except Exception:
    print("Error: Something went wrong!")