class Student:
    def __init__(self):
        self.name = ""
        self.roll_no = 0
        self.marks = 0
    def set_marks(self,name,roll_no,marks):
        self.__name = name
        self.__roll_no = roll_no
        if 0<= marks <= 100:
         self.__marks = marks
        else:
           print("Invalid marks")
    def get_marks(self):
        print("Student Name:",self.__name)
        print("Student Roll No. :",self.__roll_no)
        print("Student Marks:",self.__marks)
s1 = Student() 
s1.set_marks("Priya",101,85)
s1.get_marks()