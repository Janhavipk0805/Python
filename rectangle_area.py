class Rectangle:
    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth
    def display(self):
        area = self.length * self.breadth
        print("Length:",self.length)
        print("Breadth:",self.breadth)
        print("Area:",area)

length = int(input("Enter length:"))
breadth = int(input("Enter breadth:"))

r1 = Rectangle(length , breadth)
r1.display()
