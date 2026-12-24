class Employee:
    def __init__(self):
        self.__salary = 25000
    def get_salary(self):
        return self.__salary
e1 = Employee()
print("Employee Salary:",e1.get_salary())