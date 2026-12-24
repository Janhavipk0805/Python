class BankAccount:
    def __init__(self):
        self.__balance = 0
        self.__name =""
    @property
    def balance(self):
        return self.__balance
    @balance.setter
    def balance(self,balance):
        if balance >= 0:
            self.__balance = balance
        else:
            print("Invalid balance")
    @property
    def acc_holder_name(self):
        return self.__name
    @acc_holder_name.setter
    def acc_holder_name(self,name):
        self.__name = name
name = input("Enter name:")
balance = int(input("Enter balance:"))
b1 = BankAccount()
b1.balance = balance
b1.acc_holder_name = name
print("Account holder name:",b1.acc_holder_name)
print("Balance:",b1.balance)
