class Book:
    def __init__(self,title):
        self.title = title
class Library:
    def __init__(self):
        self.books = []
    def add_book(self,b):
        self.books.append(b)
    def display(self):
        for b in self.books:
            print(b.title)
l1 = Library()

t1 = input("Enter title of book:")
t2 = input("Enter title of book:")
t3 = input("Enter title of book:")

l1.add_book(Book(t1))
l1.add_book(Book(t2))
l1.add_book(Book(t3))

l1.display()

print("Total books:",len(l1.books))