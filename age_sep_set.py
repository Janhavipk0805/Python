class Employee:
    def __init__(self):
        self.__age = 0
    def set_age(self,age):
        self.__age = age
    def get_age(self):
        return self.__age
e1 = Employee()
e1.set_age(23)
print("Employee age:",e1.get_age())