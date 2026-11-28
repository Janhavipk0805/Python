class Student:
    def set_details(self,name,roll_no,marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
    def calculate_grade(self):
        if self.marks >= 75:
            return "A"
        elif self.marks >= 60:
            return "B"
        else:
            return "C"
    def display(self):
        print("Student name:",self.name)
        print("Student Roll No:",self.roll_no)
        print("Student marks:",self.marks)
        print("Student Grade:",self.calculate_grade())
s1 = Student()
s2 = Student()
s1.set_details("Rahul",101,85)
print("\nStudent 1 details:")
s1.display()
s2.set_details("Priya",102,65)
print("\nStudent 2 details:")
s2.display()
