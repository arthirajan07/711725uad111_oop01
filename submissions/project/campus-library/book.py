class Book:
    def __init__(self, title, author, copies=1):
        self.title = title
        self.author = author
        self._copies = copies

    @property
    def available(self):
        return self._copies

    @classmethod
    def from_line(cls, line):
        title, author, copies = line.split(";")
        return cls(title, author, int(copies))

    def borrow(self):
        if self._copies > 0:
            self._copies -= 1
            return True
        return False

    def give_back(self):
        self._copies += 1

    def describe(self):
        return f"{self.title} by {self.author} ({self.available} available)"