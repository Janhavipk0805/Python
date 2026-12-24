class Employee:
    def set_details(self,name,id,salary):
        self.name = name
        self.id = id
        self.salary = salary
    def display(self):
        print("Emp Name:",self.name)
        print("Emp ID:",self.id)
        print("Emp Salary:",self.salary)
e1 = Employee()
e2 = Employee()

e1.set_details("Amit",101,25000)
e2.set_details("Priya",102,35000)

print("\nEmployee 1 Details:")
e1.display()

print("\nEmployee 2 Details:")
e2.display()