import math as m
class Student:
    def __init__(self):
        self.__name = ""
        self.__python = 0
        self.__dsa = 0
        self.__adbms = 0
    def set_marks(self,name,python,dsa,adbms):
        self.__name = name
        self.__adbms = adbms
        self.__dsa = dsa
        self.__python = python
    def get_marks(self):
        total = self.__python + self.__dsa + self.__adbms
        per = m.ceil(total/3)
        if per >= 75:
            print("Grade: A")
        elif per >= 60:
            print("Grade: B")
        elif per >= 40:
            print("Grade C")
        else:
            print("Fail")
        print("Name:",self.__name)
        print("Python:",self.__python)
        print("DSA:",self.__dsa)
        print("ADBMS:",self.__adbms)
        print("Total:",total)
        print("Percentage:",per)
        if per >= 40:
            print("Pass")
        else:
            print("Fail")
s1 = Student()
print("\nStudent 1 details:")
name = input("Enter name:")
python = int(input("Enter python marks:"))
dsa = int(input("Enter dsa marks:"))
adbms = int(input("Enter adbms marks:"))

s1.set_marks(name,python,dsa,adbms)
s1.get_marks()

s2 = Student()
print("\nStudent 2 details:")
name = input("Enter name:")
python = int(input("Enter python marks:"))
dsa = int(input("Enter dsa marks:"))
adbms = int(input("Enter adbms marks:"))

s2.set_marks(name,python,dsa,adbms)
s2.get_marks()
