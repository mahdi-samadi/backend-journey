

class Book:
    def __init__(self, title, author, is_available = True):
        self.title = title
        self.author = author
        self.is_available = is_available

    def borrow(self):
        if self.is_available:
            self.is_available = False
            print(f"You borrowed {self.title}")
        else:
            print(f"{self.title} is already borrowed.")

    def return_book(self):
        self.is_available = True
        print("The Book of Return")

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
    def find_book(self, titles):
        for book in self.books:
            print(f"DEBUG -> checking: {book.title} == {titles}")
            if book.title == titles:
                return book
        return None
    def count_available_books(self):
        count = 0
        for book in self.books:
            if book.is_available:
                count += 1
        return count

b1 = Book("haripater", "jamshid", True)
b2 = Book("zibaro", "Eli", False)
b3 = Book("dozdan", "Mahdi", True)

my_lib = Library()

my_lib.add_book(b1)
my_lib.add_book(b2)
my_lib.add_book(b3)

my_lib.find_book("haripater")
b1.borrow()
b1.borrow()
print(my_lib.count_available_books())
b1.return_book()
print(my_lib.count_available_books())


