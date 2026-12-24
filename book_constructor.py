class Book:
    def __init__(self):
       self.title = "Python Programming"
       self.author = "James"
       self.price = 550
    def display(self):
        print("Book title:",self.title)
        print("Book Author:",self.author)
        print("Book price:",self.price)
b1 = Book()
b1.display()