
#  BASIC DECORATOR


def mydecorator(func):
    def wrapper():
        print("Before function")
        func()
        print("After function")
    return wrapper

@mydecorator
def myfunction():
    print("Hello Amna")

print("\n--- Basic Decorator ---")
myfunction()



# LOGGING DECORATOR


def log(func):
    def wrapper():
        print("Function started")
        func()
        print("Function ended")
    return wrapper

@log
def task():
    print("Doing task")

print("\n--- Logging Decorator ---")
task()



# ADVANCED DECORATOR (WITH *args, **kwargs)


from functools import wraps

def decorator(func):
    @wraps(func)   # preserve original function info
    def wrapper(*args, **kwargs):
        print("Before function execution")
        result = func(*args, **kwargs)
        print("After function execution")
        return result
    return wrapper

@decorator
def add(a, b):
    print("Inside function")
    return a + b

@decorator
def greet(name):
    print(f"Hello {name}")

print("\n--- Advanced Decorator ---")
result = add(5, 3)
print("Result:", result)

greet("Amna")



# CLASS METHOD DECORATOR


class Employee:
    num = 1

    @classmethod
    def show(cls):
        print(f"The class method accesses class variable: {cls.num}")

print("\n--- Class Method Decorator ---")
if __name__ == "__main__":
    e = Employee()
    e.num = 10   # instance variable (does not affect class variable)
    e.show()
    Employee.show()



# @property (GETTER)


class StudentGetter:
    def __init__(self, marks):
        self._marks = marks

    @property
    def marks(self):
        return self._marks

print("\n--- Property Getter ---")
s1 = StudentGetter(90)
print(s1.marks)



# @property (GETTER + SETTER)


class StudentSetter:
    def __init__(self, marks):
        self._marks = marks

    @property
    def marks(self):
        return self._marks

    @marks.setter
    def marks(self, value):
        if value < 0:
            print("Marks cannot be negative")
        else:
            self._marks = value

print("\n--- Property Getter + Setter ---")
s2 = StudentSetter(80)
print(s2.marks)
s2.marks = 95
print(s2.marks)



# REAL-WORLD PROPERTY EXAMPLE (FULL NAME)


class StudentName:
    def __init__(self):
        self.fname = ""
        self.lname = ""

    @property
    def name(self):
        return f"{self.fname} {self.lname}"

    @name.setter
    def name(self, value):
        parts = value.split(" ")
        self.fname = parts[0]
        self.lname = parts[1]

print("\n--- Property Real Example ---")
s3 = StudentName()
s3.name = "Amna Rana"

print(s3.fname, s3.lname)
print(s3.name)
