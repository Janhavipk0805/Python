class Employee:
    def set_details(self,emp_name,salary):
        self.emp_name = emp_name
        self.salary = salary
    def display(self):
        print("Employee name:",self.emp_name)
        print("Employee Salary:",self.salary)
    def show(self):
        self.display()
e1 = Employee()
e1.set_details("Rahul",30000)
e1.show()