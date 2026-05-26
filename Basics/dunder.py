# dunder = double underscore
class overload:
    def __init__(self,n):
        self.n=n

    def __add__(self,num):
        return self.n + num.n
    def __mul__(self,num):
        return self.n * num.n
    def __sub__(self,num):
        return self.n - num.n
n=overload(2)
m=overload(3)
print(n+m)
print(n*m)
print(n-m)


class Student:
    def __init__(self, name):
        self.name = name

s = Student("Amna")
print(s)

class Student:
    def __init__(self, name):
        self.name = name
    def __str__(self):
        return f"Your name is : {self.name}"
s = Student("Amna")
print(s)


class Book:
    def __init__(self, title, price):
        self.title = title
        self.price = price

    def __str__(self):
        return f"{self.title} costs {self.price} PKR"

b = Book("Python Basics", 500)
print(b)


class Test:
    def __str__(self):
        return "STR method"

    def __repr__(self):
        return "REPR method"

t = Test()
print(t)   # uses __str__
t         # uses __repr__ in interpreter
