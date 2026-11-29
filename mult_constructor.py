class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def display(self):
        print("Student Name =",self.name)
        print("Student Marks=",self.marks)
s1 = Student("Rahul",85)
s2 = Student("Priya",90)
print("\nStudent 1 details:")
s1.display()    
print("\nStudent 2 details:")
s2.display()