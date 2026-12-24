class Student:
    def display(self,name,roll_no):
        self.name = name
        self.roll_no = roll_no
        print("Student name:",self.name)
        print("Student Roll No.:",self.roll_no)
s1 =Student()

n = input("Enter your name:")
r = int(input("Enter Roll No.:"))

s1.display(n,r)