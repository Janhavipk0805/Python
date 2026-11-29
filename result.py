import math as m
class Student:
    def __init__(self):
        self.__name =""
        self.__python = 0
        self.__dsa = 0
        self.__adbms = 0
    def set_marks(self,name,dsa,adbms,python):
        self.__name = name
        self.__dsa = dsa
        self.__adbms = adbms
        self.__python = python
    def get_result(self):
        total = self.__python + self.__adbms + self.__dsa
        per = m.ceil(total/3)
        print("Name:",self.__name)
        print("Python:",self.__python)
        print("DSA:",self.__dsa)
        print("ADBMS:",self.__adbms)
        print("Total:",total)
        print("Percentage:",per)
s1 = Student()
s1.set_marks("Priya",65,75,80)
s1.get_result()