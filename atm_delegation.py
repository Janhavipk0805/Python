class Account:
    def check_balance(self):
        print("Balance: 5000")
class ATM:
    def __init__(self):
        self.a = Account()
    def withdraw(self):
        self.a.check_balance()
        print("Withdrawal completed")
a1 = ATM()
a1.withdraw()