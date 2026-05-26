# grade system
print("Grade System")
marks = 75

if marks >= 90:
    print("A grade")
elif marks >= 70:
    print("B grade")
elif marks >= 50:
    print("C grade")
else:
    print("Fail")


# nested if example
print("Nested If Example")

age = 20
has_id = True

if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("ID required")
else:
    print("Underage")


# ternary operator
print("Ternary Operator")
age = 20
status = "adult" if age > 18 else "minor"
print(status)


# logical operators
print("Logical Operators")
age = 25
salary = 50000

if age > 18 and salary > 30000:
    print("Eligible for loan")


# membership operator
print("Membership Operator")
name = "Amna"

if "A" in name:
    print("Found")


# identity operator
print("Identity Operator")
x = None

if x is None:
    print("No value")


# match case
print("Match Case")
day = "Monday"

match day:
    case "Monday":
        print("Start of week")
    case "Friday":
        print("Weekend coming")
    case _:
        print("Normal day")


# short circuit
print("Short Circuit")
a = True or print("Hello")
print(a)


# largest number
print("Largest Number")
a, b, c = 10, 20, 15

if a >= b and a >= c:
    print("A is largest")
elif b >= a and b >= c:
    print("B is largest")
else:
    print("C is largest")


# login system
print("Login System")
username = "amna"
password = "1234"

u = input("Enter username: ")
p = input("Enter password: ")

if u == username and p == password:
    print("Login successful")
else:
    print("Invalid credentials")


# even or odd
print("Even or Odd")
num = 7

if num % 2 == 0:
    print("Even")
else:
    print("Odd")


# positive negative
print("Positive Negative")
num = -5

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


# leap year check
print("Leap Year Check")
year = 2024

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap Year")
else:
    print("Not a Leap Year")


# password strength
print("Password Strength")
password = "abc12345"

if len(password) >= 8:
    print("Strong password")
else:
    print("Weak password")


# list check
print("List Check")

numbers = [1, 2, 3]

if numbers:
    print("List is not empty")
else:
    print("List is empty")


# name validation
name = input("Enter your name: ")
l = ["amna", "hira", "arooj", "hibba", "alina"]

if (name.lower() in l and name.lower().startswith("a")):
    print(f"Hello {name.upper()}")
