class Student:
    def __init__(self,rollno,name,course):
        self.rollno = rollno
        self.name = name
        self.course = course
    def display(self):
        print("Student Roll No:",self.rollno)
        print("Student name:",self.name)
        print("Student course:",self.course)
s1 = Student(101,"Rahul","MCA")
print("\nStudent 1 details:")
s1.display()
s2 = Student(102,"Priya","MCA")
print("\nStudent 2 details:")
s2.display()