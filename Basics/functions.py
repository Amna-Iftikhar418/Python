# def function_name():
#     # code block
#     print("Hello from function")
# Calling a function
# function_name()

def greet():
    print("Hello Amna")

greet()


def greet(name):
    print("Hello", name)

greet("Fajar")
greet("Hira")

def add(a,b):
    return a+b
result=add(5,4)
print(result)

def square(x):
    return x * x

print(square(4))


# Types of Function Arguments

# Positional Arguments

def info(name, age):
    print(name, age)

info("Amna", 20)

# Keyword Arguments

def info(name, age):
    print(name, age)

info(age=20, name="Amna")

# Default Arguments

def greet(name="User"):
    print("Hello", name)

greet()
greet("Amna")

# Variable-Length Arguments
# *args (multiple values)
def total(*numbers):
    print(sum(numbers))
total(1,2,3,4)

def info(**data):
    print(data)

info(name="Amna", age=20, city="Punjab")


# Lambda Functions (Anonymous Functions)
# lambda arguments: expression

squares =lambda x:x*x
print(squares(5))

add = lambda a, b: a + b
print(add(3, 7))

# Scope of Variables in Functions
# Local Variable
def test():
    x = 10
    print(x)

test()

# Global Variable
x = 20

def show():
    print(x)

show()

# Nested Functions
def outer():
    def inner():
        print("Inner function")
    inner()

outer()

# Recursion (Function calling itself)

# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         res= n*factorial(n-1)
#         return res
    
# n=int(input("Enter a number here to find factorial: "))
# print(factorial(n))


# def greatest(a,b,c):
#     if a>b and a>c:
#         return f"{a} is greatest number"
#     elif b>a and b>c:
#         return f"{b} is greatest number"
#     else:
#         return f"{c} is greatest number"

# a=int(input("Enter a: "))
# b=int(input("Enter b: "))
# c=int(input("Enter b: "))
# result= greatest(a,b,c)
# print(result)

# def temperature(temp):
#     return (9/5 * temp) + 32

# temp = float(input("enter temp in celsius: "))
# print(temperature(temp))

def addition(n):
    if n==1:
        return 1
    else:
        return n+addition(n-1)

print(addition(4))

def func(lis,word):
    n=[]
    for item in lis:
        if not(item==word):
            n.append(item.strip(word))
    return n
l=["laiba","sana","hina"]
print(func(l,"a"))
