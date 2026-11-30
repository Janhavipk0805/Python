class Book:
    def read(self):
        print("Reading book")
class Library:
    def __init__(self):
      self.b = Book()
    def open_book(self):
        self.b.read()
        print("Library opened")
l= Library()
l.open_book()