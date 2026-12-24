class BankAccount:
    def __init__(self):
        self.__balance = 5000
    def get_balance(self):
        return self.__balance
b1 = BankAccount()
print("Balance:",b1.get_balance())   