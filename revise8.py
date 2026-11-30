class Employee:
    def __init__(self):
        self.__salary = 0
    @property
    def salary(self):
        return self.__salary
    @salary.setter
    def salary(self,salary):
        if salary >0:
            self.__salary = salary
        else:
            print("Invalid data")
sal = int(input("Enter salary:"))
e1 = Employee()
e1.salary = sal
print("Employee Salary:",e1.salary)