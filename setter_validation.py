class Student:
    def __init__(self):
        self.__marks = 0
    def set_marks(self,marks):
        if 0<= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid input")
    def get_marks(self):
        return self.__marks
s1 = Student()
s1.set_marks(85)
print("Marks:",s1.get_marks())