from item import Item

class EBook(Item):
    def __init__(self, title, author, size):
        super().__init__(title, author)
        self.size = size

    def borrow(self):
        return True

    def describe(self):
        return f"{self.title} by {self.author} (e-book, {self.size} MB)"

    def loan_days(self):
        return 7

    def __repr__(self):
        return f"EBook({self.title!r}, {self.author!r}, {self.size})"