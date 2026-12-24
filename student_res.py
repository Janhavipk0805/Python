import math as m
class Student:
    def __init__(self):
        self.__name =""
        self.__python = 0
        self.__dsa = 0
        self.__adbms = 0
    def set_marks(self,name,python,dsa,adbms):
        self.__name = name
        self.__python = python
        self.__dsa = dsa
        self.__adbms = adbms
    def get_result(self):
        total = self.__python + self.__dsa + self.__adbms
        per = m.ceil(total/3)

        print("Name:",self.__name)
        print("Python:",self.__python)
        print("DSA:",self.__dsa)
        print("ADBMS:",self.__adbms)
        print("Total:",total)
        print("Percentage:",per)
s1 = Student()
s1.set_marks("Sneha",85,90,88)
s1.get_result()