class Account:
    def display(self):
        print("Account details")
class Bank:
    def __init__(self):
        self.a = Account()
    def show(self,name):
        self.a.display()
        self.name = name
        print("Account holder name:",self.name)
name = input("Enter name:")
b1 = Bank()
b1.show(name)
