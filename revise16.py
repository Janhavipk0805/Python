class Account:
    def display(self):
        print("Account details")
class Bank:
    def __init__(self):
        self.acc = Account() #create account object
    def show(self):
        self.acc.display()
        print("Delegation created")
b = Bank()
b.show()