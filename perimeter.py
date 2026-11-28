class Rectangle:
    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth
    def calculate_perimter(self):
     perimeter = 2*(self.length+self.breadth)
     print("Length:",self.length)
     print("Breadth:",self.breadth)
     print("Perimeter:",perimeter)
length = int(input("Enter length:"))
breadth = int(input("Enter breadth:"))

r1= Rectangle(length,breadth)
r1.calculate_perimter()