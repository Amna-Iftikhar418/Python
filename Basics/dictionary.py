# create dictionary
student = {
    "name": "Amna",
    "age": 20,
    "degree": "BsCs"
}

# print dictionary
print(student)

# get all items
print(student.items())

# get all keys
print(student.keys())

# get all values
print(student.values())

# get value safely
print(student.get("age"))

# access value directly
print(student["name"])


# add new key
student["semester"] = 6

# print dictionary with type
print(student, type(student))


# create dictionary using dict()
student = dict({"name": "hira", "age": 20, "list": [1, 2, 3, 4]})
print(student)


# iterate keys
for key in student:
    print(key)


# iterate values
for value in student.values():
    print(value)


# iterate key value pairs
for key, value in student.items():
    print(key, value)


# separator
print("-------------------")

# get list value
print(student.get("list"), type(student))


# create dictionary using keyword arguments
student = dict(name="Amna", age=19)
print(student)


# remove key
student.pop("age")
print(student)


# add default value
student.setdefault("city", "Lahore")
print(student)


# update dictionary
student.update({"age": 20})
print(student)


# copy dictionary
student2 = student.copy()
print(student2)


# create dictionary from keys
print(dict.fromkeys(["a", "b", "c"], 0))


# remove last inserted item
print(student.popitem())
print(student)


# clear dictionary
student.clear()
print(student)


# employee dictionary
employee = {
    "id": 101,
    "name": "Amna",
    "salary": 50000,
    "skills": ["Python", "SQL", "AI"]
}
print(employee)


# access nested value
print(employee["skills"][0])


# get values
print(employee.values())


# get keys
print(employee.keys())


# get items
print(employee.items())


# dictionary comprehension syntax
# {key_expression: value_expression for item in iterable if condition}


# create dictionary from list
names = ["amna", "ali", "hira"]
d = {name: len(name) for name in names}
print(d)


# even odd dictionary
d = {x: "even" if x % 2 == 0 else "odd" for x in range(5)}
print(d)


# duplicate even odd dictionary
d = {x: "even" if x % 2 == 0 else "odd" for x in range(5)}
print(d)


# square values dictionary
d = {x: x*x for x in range(5)}
print(d)


# dictionary problem example
# words = {
#     "invoke": "call something",
#     "delete": "remove"
# }
# inp = input("get Meaning: ")
# print(words.get(inp))


# user input dictionary
dic = {}
for i in range(3):
    name = input("enter your name: ")
    inp = input("Enter your favourite language: ")
    # dic[name]=inp
    dic.update({name: inp})

print(dic)
