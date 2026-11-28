class Employee:
    def __init__(self):
       self.name = "Rahul"
       self.id = 101
       self.salary = 25000

    def display(self):
        print("Name:",self.name)
        print("ID:",self.id)
        print("Salary:",self.salary)
print("\nEmployee 1:")
e1 = Employee()
e1.display()
print("\nEmployee 2:")
e2 = Employee()
e2.name = "Priya"
e2.id = 102
e2.salary = 30000
e2.display()