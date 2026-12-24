class Student:
    def __init__(self):
        self.__name = ""
        self.__rollno = 0
        self.__marks = 0
    def set_data(self,name,rollno,marks):
        self.__name = name
        self.__rollno = roll_no
        if 0 <= marks <=100:
            self.__marks = marks
        else:
            print("Invalid marks")
    def get_data(self):
        print("Name:",self.__name)
        print("Roll Number:",self.__rollno)
        print("Marks:",self.__marks)
        return self.__name
        return self.__rollno
name = input("Enter name:")
roll_no = int(input("Enter roll number:"))
marks = int(input("Enter marks:"))

s1 = Student()
s1.set_data(name,roll_no,marks)
print("\nStudent Details:")
s1.get_data()
