class Student:
    def __init__(self):
        self.__name = ""
        self.__rollno = 0
        self.__marks = 0
    def set_data(self,name,rollno,marks):
        self.__name = name
        self.__rollno = rollno
        if 0<= marks <=100:
         self.__marks = marks
        else:
           print("Invalid marks")
    def get_data(self):
       print("Student Name:",self.__name)
       print("Student Roll No:",self.__rollno)
       print("Student marks:",self.__marks)
s1 = Student()
s1.set_data("Rahul",12,90)
s1.get_data()
