class Engine:
    def display(self):
        print("Engine started")
class Car:
    def __init__(self):
        self.e = Engine()
    def drive(self,name):
        self.e.display()
        self.name = name
        print("Owner's name:",self.name)
        print("Car moving")
name = input("Enter name:")
c1 = Car()
c1.drive(name)