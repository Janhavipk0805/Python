class ShoppingCart:
    def __init__(self):
        self.total = 0
    def add_item(self,price):
        if price <=0:
            raise ValueError("Invalid input")
        self.total += price
    def display(self):
        print("Total:",self.total)
try:
    p1 = int(input("Enter price of item:"))
    p2 = int(input("Enter price of item:"))
    p3 = int(input("Enter price of item:"))
    s1 = ShoppingCart()
    s1.add_item(p1)
    s1.add_item(p2)
    s1.add_item(p3)
    s1.display()
except ValueError as e:
    print("Error:",e)
finally:
    print("Thank you")