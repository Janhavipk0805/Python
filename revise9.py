class Product:
    def __init__(self):
        self.__price = 0
        self.__pname =""
    @property
    def price(self):
        return self.__price
    @price.setter
    def price(self,price):
        if price >0:
            self.__price = price
        else:
            print("Invalid price")
    @property
    def pname(self):
        return self.__pname
    @pname.setter
    def pname(self,name):
        self.__pname = name
price = int(input("Enter price:"))
name = input("Enter product name:")
p1 = Product()
p1.price = price
p1.pname = name
print("Product name:",p1.pname)
print("Product price:",p1.price)
