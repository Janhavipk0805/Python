class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def display(self):
        if self.marks<0 or self.marks>100:
            raise ValueError("Invalid integer")
        else:
            print("Name:",self.name)
            print("Marks:",self.marks)
try:
    s1 = Student("Rahul",101)
    s1.display()
except ValueError as e:
    print("Error:",e)

