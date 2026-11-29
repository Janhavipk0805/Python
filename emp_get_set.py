class Employee:
    def __init__(self):
        self.__empid = 0
        self.__name = ""
        self.__salary = 0
    def set_details(self,empid,name,salary):
        self.__empid = empid
        self.__name = name
        self.__salary = salary
    def get_details(self):
        print("Employee Id:",self.__empid)
        print("Employee name:",self.__name)
        print("Employee Salary:",self.__salary)
e1 = Employee()
e1.set_details(1001,"Rahul",45000)
e1.get_details()