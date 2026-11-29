class BankAccount:
    def __init__(self):
        self.__balance = 0
    def set_balance(self,balance):
        self.__balance = balance
    def get_balance(self):
        return self.__balance
b1 =BankAccount()
b1.set_balance(5000)
print("Updated balance:",b1.get_balance())