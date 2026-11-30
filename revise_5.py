class Employee:
    def __init__(self):
        self.__name = ""
        self.__salary = 0
    def set_name(self,name):
        self.__name = name
    def set_salary(self,salary):
        if salary >0:
            self.__salary = salary
        else:
            print("Invalid data")
    def get_name(self):
        return self.__name
    def get_salary(self):
        return self.__salary
name = input("Enter employee name:")
sal = int(input("Enter salary:"))
e1 = Employee()
e1.set_name(name)
e1.set_salary(sal)
print("Employee name:",e1.get_name())
print("Employee salary:",e1.get_salary())