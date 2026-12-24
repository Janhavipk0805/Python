class Employee:
    def __init__(self):
        self.__salary = 0
    def set_salary(self,salary):
        if salary > 0:
            self.__salary = salary
        else:
            print("Invalid salary")
    def get_salary(self):
        return self.__salary
sal = int(input("Enter salary:"))
e1 = Employee()
e1.set_salary(sal)
print("Employee Salary:",e1.get_salary())
