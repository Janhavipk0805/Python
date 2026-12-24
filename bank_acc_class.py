class BankAccount:
    def __init__(self,holder,number,balance):
        self.holder = holder
        self.number = number
        self.balance = balance
    def display(self):
        print("Account holder:",self.holder)
        print("Account number:",self.number)
        print("Account balance:",self.balance)
b1 = BankAccount("Rahul",12345,25000)
b1.display()