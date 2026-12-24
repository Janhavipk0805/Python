class Employee:
    def __init__(self):
        self.__name = ""
    def set_name(self,name):
        self.__name = name
    def get_name(self):
        return self.__name
e1  =Employee()
e1.set_name("Janhavi")
print("Employee name:",e1.get_name())