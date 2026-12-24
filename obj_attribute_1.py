class Employee:
    def set_details(self,emp_name,id,salary):
        self.emp_name = emp_name
        self.id = id
        self.salary = salary
    def display(self):
        print("Employee Name:",self.emp_name)
        print("Employee ID:",self.id)
        print("Employee Salary:",self.salary)

e1 = Employee()
e1.set_details("Rahul",101,30000)
e1.display()