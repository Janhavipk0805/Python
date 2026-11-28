class Employee:
    def __init__(self):
      self.name = "Atharva"
      self.id = 101
      self.salary = 30000
    def display(self):
       print("Employee Name:",self.name)
       print("Employee ID:",self.id)
       print("Employee Salary:",self.salary)
e1 = Employee()
e1.display()