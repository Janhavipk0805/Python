
# Employee Salary Management System

import threading

# Create Employee class
class Employee:

    # Constructor
    def __init__(self, eid, name, salary):
        self.eid = eid
        self.name = name
        self.salary = salary
        self.hra = 0
        self.da = 0
        self.total = 0

    # Calculate salary method
    def calculate_salary(self):
        print("\n--- Salary Calculation ---")

        self.hra = self.salary * 0.20
        self.da = self.salary * 0.10

        self.total = self.salary + self.hra + self.da

        print("HRA:", self.hra)
        print("DA:", self.da)
        print("Total Salary:", self.total)

    # Display employee details
    def display_employee(self):
        print("\n--- Employee Details ---")
        print("Employee ID:", self.eid)
        print("Employee Name:", self.name)
        print("Basic Salary:", self.salary)
        print("Final Salary:", self.total)


try:
    # Accept employee details
    eid = input("Enter Employee ID: ")

    if not eid.isdigit():
        raise ValueError("Employee ID must be numeric!")

    name = input("Enter Employee Name: ")

    if name.strip() == "":
        raise ValueError("Employee Name cannot be empty!")

    salary = float(input("Enter Basic Salary: "))

    # Validate salary
    if salary <= 0:
        raise ValueError("Salary must be greater than zero!")

    # Create object
    obj = Employee(eid, name, salary)

    # Create threads
    t1 = threading.Thread(target=obj.calculate_salary)
    t2 = threading.Thread(target=obj.display_employee)

    # Start calculation thread
    t1.start()
    t1.join()

    # Start employee details thread
    t2.start()
    t2.join()

except ValueError as e:
    print("Error:", e)

except Exception:
    print("Something went wrong!")
