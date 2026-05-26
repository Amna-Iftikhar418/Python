# Without walrus operator
# The walrus operator was introduced in Python 3.8.
# assignment expression operator.
n = len([1, 2, 3])
if n > 2:
    print(n)

# With walrus operator
if(n:=len([1,2,3,4]))>2:
    print(n)


# while(line:=input("Enter text here: ")) !="quit":
#     print(line)



x: int =5
y: int =6

print(x+y)

def func(a:int,b:int)->int:
    return a-b

print(func(23,13))


age:int=20
def greet(name:str)->str:
    return f"Hello {name}"

print(greet("Aman"))