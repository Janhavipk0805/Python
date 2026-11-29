import math as m
class Employee:
    def __init__(self,emp_name,emp_salary):
        self.name = emp_name
        self.salary = emp_salary
    def calculate_bonus(self):
        if self.salary >= 50000:
            bonus = self.salary * 10/100
            return bonus
        else:
            bonus = self.salary * 5/100
            return bonus
    def display(self):
        print("Employee name :",self.name)
        print("Employee salary:",self.salary)
        print("Bonus:",self.calculate_bonus())
e1 = Employee("Amit",60000)
e1.display()
        