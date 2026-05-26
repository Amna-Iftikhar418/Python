#  output of input is always string
name= input("Enter your name: ")
print(name.upper())

print("Perform sum of two numbers: ")
a=int(input("Enter first number: ")) #typecasting perform by int() here
b=int(input("Enter second number: "))
print(f"Sum of two numbers is: {a+b}")


print("Average of two numbers: ")
num= list(map(int,input("enter two numbers: ").split()))
avg=sum(num)/len(num)
print(f"average is : {avg}")

import math
print("Square root of a numbers: ")
num=int(input("Enter a number here: "))
print(f"square root of number is : {math.sqrt(num)}")