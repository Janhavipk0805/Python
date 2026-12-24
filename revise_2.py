class Product:
    def __init__(self,pid,pname,price):
        self.pid = pid
        self.pname = pname
        self.price = price
    def display(self):
        print("Product ID:",self.pid)
        print("Product name:",self.pname)
        print("Product price:",self.price)
p1 = Product(101,"Laptop",50000)
print("\nProduct 1 details:")
p1.display()
p2 = Product(102,"Mouse",500)
print("\nProduct 2 details:")
p2.display()
        