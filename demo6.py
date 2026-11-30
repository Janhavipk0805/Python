class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def calculate_bonus(self):
        if self.salary >= 50000:
            bonus = self.salary * 10/100
            return bonus
        else:
            bonus = self.salary * 5/100
            return bonus
    def display(self):
        print("Employee name:",self.name)
        print("Employee salary:",self.salary)
        print("Bonus:",self.calculate_bonus())
e1 = Employee("Priya",40000)
e1.display()