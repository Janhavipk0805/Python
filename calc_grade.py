class Student:
    def __init__(self):
        self.marks = 0
    def set_marks(self,marks):
        self.marks = marks
    def calculate_grade(self):
           if self.marks < 0 or self.marks > 100: 
            raise ValueError("Enter valid number ")
           if 90 <= self.marks <=100:
            return "A"
           elif self.marks >= 75:
            return "B"
           elif self.marks >= 60:
            return "C"
           elif self.marks >= 40:
            return "D"
           else:
            return "Fail"
 
    def display(self):
        print("Marks:",self.marks)
        print("Grade:",self.calculate_grade())
try:
    marks = int(input("Enter marks:"))
    s1 = Student()
    s1.set_marks(marks)
    s1.display()
except ValueError as e:
    print("Error:",e)