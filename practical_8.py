
# Bank Account Management System

import threading

# Create BankAccount class
class BankAccount:

    # Constructor
    def __init__(self, acc, name, balance):
        self.acc = acc
        self.name = name
        self.balance = balance

    # Deposit method
    def deposit(self, amount):
        print("\n--- Deposit ---")
        self.balance = self.balance + amount
        print("Amount deposited:", amount)

    # Withdraw method
    def withdraw(self, amount):
        print("\n--- Withdrawal ---")

        if amount > self.balance:
            raise ValueError("Insufficient balance!")

        self.balance = self.balance - amount
        print("Amount withdrawn:", amount)

    # Display balance
    def display_balance(self):
        print("\n--- Account Details ---")
        print("Account Number:", self.acc)
        print("Account Holder:", self.name)
        print("Final Balance:", self.balance)


try:
    # Accept account details
    acc = input("Enter Account Number: ")

    if not acc.isdigit():
        raise ValueError("Account Number must be numeric!")

    name = input("Enter Account Holder Name: ")

    if name.strip() == "":
        raise ValueError("Name cannot be empty!")

    balance = float(input("Enter Initial Balance: "))
    deposit = float(input("Enter Deposit Amount: "))
    withdraw = float(input("Enter Withdrawal Amount: "))

    # Validate amounts
    if balance < 0:
        raise ValueError("Balance cannot be negative!")

    if deposit <= 0 or withdraw <= 0:
        raise ValueError("Amounts must be greater than zero!")

    if withdraw > balance + deposit:
        raise ValueError("Insufficient balance!")

    # Create object
    obj = BankAccount(acc, name, balance)

    # Create deposit thread
    t1 = threading.Thread(target=obj.deposit, args=(deposit,))

    # Create withdrawal thread
    t2 = threading.Thread(target=obj.withdraw, args=(withdraw,))

    # Execute deposit first
    t1.start()
    t1.join()

    # Execute withdrawal after deposit
    t2.start()
    t2.join()

    # Display final balance
    obj.display_balance()

except ValueError as e:
    print("Error:", e)

except Exception:
    print("Something went wrong!")
