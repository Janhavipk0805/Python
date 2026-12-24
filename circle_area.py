class Circle:
    def __init__(self,radius):
        self.radius = radius

    def calculate_area(self):
        area = 3.14 * self.radius * self.radius
        print("Radius:",self.radius)
        print("Area of circle",area)
radius = int(input("Enter radius:"))
c1 = Circle(radius)
c1.calculate_area()