# for variable in sequence:
#     # code block

fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)

for i in range(5):
    print(i)

for i in range(1, 10, 2):
    print(i)

n = int(input("Enter a number here: "))
for i in range(1, 11):
    print(f"{n} X {i} = {n*i}")


# break example
for i in range(10):
    if i == 5:
        break
    print(i)


# continue example
for i in range(5):
    if i == 2:
        continue
    print(i)


# pass example
for i in range(3):
    pass


# string iteration
for ch in "Amna":
    print(ch)


# dictionary iteration
student = {
    "name": "Amna",
    "age": 20
}

for key, value in student.items():
    print(key, value)


# while condition:
#     # code block

i = 1

while i <= 5:
    print(i)
    i += 1


# nested loop
for i in range(3):
    for j in range(2):
        print(i, j)


# loop with else
for i in range(5):
    print(i)
else:
    print("Loop finished")


# sum of numbers
total = 0

for i in range(1, 6):
    total += i

print("Sum:", total)


# list of squares
numbers = [1, 2, 3, 4, 5]
for num in numbers:
    print(num * num)


# even numbers
for i in range(1, 11):
    if i % 2 == 0:
        print(i)


# odd numbers
for i in range(1, 11):
    if i % 2 != 0:
        print(i)


# reverse loop
for i in range(10, 0, -1):
    print(i)


# counting characters
text = "python"
count = 0
for ch in text:
    count += 1
print("Total characters:", count)


# find number in list
nums = [2, 4, 6, 8, 10]
target = 6

for num in nums:
    if num == target:
        print("Found")
        break


# multiplication table using while
num = 3
i = 1

while i <= 10:
    print(f"{num} X {i} = {num*i}")
    i += 1


# factorial using loop
n = 5
fact = 1

for i in range(1, n + 1):
    fact *= i

print("Factorial:", fact)


# infiite loop
# while True:
#     print("Running...")


# prime number
n = int(input("Enter a number here: "))

if n <= 1:
    print("Not a prime number")
else:
    for i in range(2, n):
        if (n % i == 0):
            print("Not a prime number")
            break
    else:
        print("Prime number")
