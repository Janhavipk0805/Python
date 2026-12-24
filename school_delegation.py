class Teacher:
    def teach(self):
        print("Teacher is teaching python")
class School:
    def __init__(self):
        self.t = Teacher()
    def conduct_class(self):
        self.t.teach()
        print("Class completed")
s1 = School()
s1.conduct_class()