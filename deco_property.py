class Student:
    def __init__(self):
        self.__marks = 0
    @property
    def marks(self):
        return self.__marks
    @marks.setter
    def marks(self,marks):
        if 0<= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")
s1 = Student()
s1.marks = 95
print("Marks:",s1.marks)
