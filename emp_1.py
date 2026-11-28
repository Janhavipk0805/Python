class Employee:
    def __init__(self,emp_name,emp_id,salary):
        self.emp_name = emp_name
        self.emp_id = emp_id
        self.salary = salary
    def display(self):
        print("Employee Name:",self.emp_name)
        print("Employee ID:",self.emp_id)
        print("Salary:",self.salary)
emp_name = input("Enter employee name:")
emp_id = int(input("Enter employee id:"))
salary = int(input("Enter employee salary:"))

e1 = Employee(emp_name,emp_id,salary)
print("\nEmployee details:")
e1.display()