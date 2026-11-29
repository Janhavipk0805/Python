class Employee:
    def __init__(self,name):
        self.name = name
        print("Employee created")
    def __del__(self):
        print("Employee deleted")
e1  =Employee("Amit")
del e1
        