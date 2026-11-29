class Employee:
    def __init__(self):
        self.__name = ""
        self.__empid = 0        
        self.__salary = 0
    def set_data(self,name,empid,salary):
        self.__name = name
        self.__empid = empid
        if salary > 0:
            self.__salary = salary
        else:
            print("Invalid salary")
    def get_data(self):
        print("Employee ID:",self.__empid)
        print("Employee Name:",self.__name)
        print("Employee Salary:",self.__salary)
e1 = Employee()
e1.set_data("Amit",1001,30000)
e1.get_data()