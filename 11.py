class Student:
    def __init__(self,name,roll_no):
        self.name = name
        self.roll_no = roll_no
    def display(self):
        print("Student name:",self.name)
        print("Student Roll NO:",self.roll_no)
name = input("Enter your name:")
roll_no = int(input("Enter roll no:"))
print("\nStudent Details:")
s1 = Student(name , roll_no)
s1.display()