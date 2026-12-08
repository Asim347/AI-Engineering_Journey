# Dunder means Double Underscore. These are special Python methods that begin and end with double underscores, 
# such as __init__ and __str__.
# They let your objects work with Python's built-in operations.

class Book:
    def __init__(self, title: str, pages:int):
        self.title  = title
        self.pages = pages

    def __str__(self) -> str:
        return f"{self.title} - {self.pages} pages"

    def __len__(self) -> int:
        return self.pages

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Book):
            return NotImplemented
        return self.title == other.title


book1 = Book("Python Basics", 250)
book2 = Book("Python Basics", 300)

print(book1)
print(repr(book1))
print(len(book1))
print(book1 == book2)
        