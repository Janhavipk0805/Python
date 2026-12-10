
# Railway Ticket Reservation System

import threading

# Create Railway class
class Railway:

    # Constructor
    def __init__(self, pid, name, tickets, seats):
        self.pid = pid
        self.name = name
        self.tickets = tickets
        self.seats = seats

    # Book ticket method
    def book_ticket(self):
        print("\n--- Ticket Booking ---")
        print("Tickets booked successfully!")

    # Update seats method
    def update_seats(self):
        print("\n--- Seat Update ---")
        self.seats = self.seats - self.tickets
        print("Seats updated successfully!")

    # Display details
    def display_details(self):
        print("\n--- Reservation Details ---")
        print("Passenger ID:", self.pid)
        print("Passenger Name:", self.name)
        print("Tickets Booked:", self.tickets)
        print("Remaining Seats:", self.seats)


try:
    # Accept passenger details
    pid = input("Enter Passenger ID: ")

    if not pid.isdigit():
        raise ValueError("Passenger ID must be numeric!")

    name = input("Enter Passenger Name: ")

    if name.strip() == "":
        raise ValueError("Passenger Name cannot be empty!")

    tickets = int(input("Enter Number of Tickets: "))
    seats = int(input("Enter Available Seats: "))

    # Validate tickets and seats
    if tickets <= 0:
        raise ValueError("Tickets must be greater than zero!")

    if seats < 0:
        raise ValueError("Seats cannot be negative!")

    if tickets > seats:
        raise ValueError("Not enough seats available!")

    # Create object
    obj = Railway(pid, name, tickets, seats)

    # Create threads
    t1 = threading.Thread(target=obj.book_ticket)
    t2 = threading.Thread(target=obj.update_seats)

    # Start booking thread
    t1.start()
    t1.join()

    # Start seat update thread
    t2.start()
    t2.join()

    # Display final details
    obj.display_details()

except ValueError as e:
    print("Error:", e)

except Exception:
    print("Something went wrong!")
