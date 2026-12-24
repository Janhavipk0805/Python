class Student:
    def __init__(self,rollno,name):
        self.rollno = rollno
        self.name = name
    def display(self):
        print("Roll No. :",self.rollno)
        print("Name:",self.name)
s1 = Student(101,"Rahul")
s1.display()
