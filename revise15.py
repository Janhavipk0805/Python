class Employee:
    def __init__(self):
        self.__empname = ""
        self.__salary = 0
        self.__bonus = 0
    def set_salary(self,empname,salary):
        self.__empname = empname
        self.__salary = salary
    def get_salary(self):
        bonus = self.__salary *10/100
        total_sal = self.__salary + bonus
        print("Employee name:",self.__empname)
        print("Bonus:",bonus)
        print("Total salary:",total_sal)
e1 = Employee()

empname = input("Enter employee name:")
salary = int(input("Enter salary:"))

e1.set_salary(empname,salary)
e1.get_salary()