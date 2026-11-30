class Student:
    def __init__(self):
        self.__name = ""
        self.__marks = 0
    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self,name):
        self.__name = name
    @property
    def marks(self):
        return self.__marks
    @marks.setter
    def marks(self,marks):
     if 0 <= marks <= 100:
        self.__marks = marks
     else:
        print("Invalid marks")
name = input("Enter name:")
marks = int(input("Enter marks:"))
s1 = Student()
s1.name = name
print("Student name:",s1.name)
s1.marks = marks
print("Student marks:",s1.marks)
