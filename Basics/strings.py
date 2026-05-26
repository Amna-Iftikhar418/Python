name = "Amna"
msg = 'Hello'
para = """This is
multi-line string"""

s = "hello"
print(s[0])   # h

s = "Python"

print(s[0])    # P
print(s[-1])   # n

print(s[0:4])  # Pyth
print(s[:3])   # Pyt
print(s[::2])  # Pto


s = "hello"
print(s.upper() )     # HELLO
print(s.lower() )     # hello
print(s.capitalize()) # Hello
print(s.title() )     # Hello World
print(s.swapcase() )  # HELLO -> hello

s = "python"

print(s.find("t")  )   # 2
print(s.index("t") )   # 2 (error if not found)
print(s.count("o"))    # 1


s = "abc123"

print(s.isalnum())   # True
print(s.isalpha() )  # False
print(s.isdigit() )  # False
print(s.islower() )  # True
print(s.isupper() )  # False
print(s.isspace() )  # False

s = "hello"

print(s.replace("h", "y"))  # yello
print(s.strip())         # remove spaces
print(s.lstrip())           # left spaces
print(s.rstrip())           # right spaces

s = "a,b,c"

print(s.split(","))   # ['a', 'b', 'c']

print(",".join(['a','b','c']))  # a,b,c

s = "python"

print(s.startswith("p"))  # True
print(s.endswith("n") )   # True

name = "Amna"
age = 19

print(f"My name is {name} and age is {age}")

print("My name is {} and age is {}".format(name, age))

s1 = "Hello"
s2 = "World"

print(s1 + s2)   # HelloWorld
print(s1 * 3)    # HelloHelloHello
print("H" in s1) # True


#problem
# import datetime
from datetime import datetime
letter = '''
Dear <|Name|>,
You are selected!
<|Date|>
'''
print(letter.replace("<|Name|>","Amna").replace("<|Date|>",str(datetime.now()))) #.replace only work with string and replace all values not only first occurance

