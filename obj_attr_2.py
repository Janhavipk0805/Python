class Book:
    def set_details(self,title,author):
        self.title = title
        self.author = author
    def display(self):
        print("Title:",self.title)
        print("Author:",self.author)
b1 = Book()
b1.set_details("Python Programming","James")
b1.display()