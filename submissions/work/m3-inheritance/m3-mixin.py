class DescribeMixin:
    def describe(self):
        attributes = ", ".join(
            f"{key}={repr(value)}" for key, value in vars(self).items()
        )
        return f"{self.__class__.__name__}({attributes})"


class Point(DescribeMixin):
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Person:
    def __init__(self, name):
        self.name = name


class Student(Person, DescribeMixin):
    def __init__(self, name, marks):
        super().__init__(name)
        self.marks = marks


p = Point(2, 3)
s = Student("Asha", 91)

print(p.describe())
print(s.describe())