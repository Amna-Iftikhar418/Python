# Creating a list
my_list = [10, 20, 30, 40]
print("Original list:", my_list)

# Add element at end
my_list.append("Amna")

# Insert at specific position
my_list.insert(1, "BSCS")

# Add multiple elements
my_list.extend(["Python", "Coding"])

# Remove first matching value
my_list.remove(20)

# Remove by index
my_list.pop(3)

# Find index of an element
print("Index of 30:", my_list.index(30))

# Print updated list
print("Updated list:", my_list)

# Count occurrences
print("Count of Amna:", my_list.count("Amna"))

# Reverse list
my_list.reverse()
print("Reversed list:", my_list)

# Copy list
copy_list = my_list.copy()
print("Copied list:", copy_list)

# Clear all elements
my_list.clear()
print("After clear:", my_list)

# SORTING LIST
numbers = [1, 9, 78, 4, 7, 2, 9, 30]

# Ascending order
numbers.sort()
print("Ascending:", numbers)

# Descending order
numbers.sort(reverse=True)
print("Descending:", numbers)

# REMOVE EXAMPLE

num_list = [1, 2, 3, 4]
num_list.remove(2)
print("After removing 2:", num_list)

# BASIC FUNCTIONS

li = [1, 2, 3, 4]

print("Sum:", sum(li))
print("Minimum:", min(li))
print("Maximum:", max(li))
print("Length:", len(li))

# SLICING

print("Slice [1:3]:", li[1:3])

# USER INPUT EXAMPLE - FRUITS

print("\nEnter 5 fruits you like:")
fruits_list = []

for i in range(5):
    fruit = input(f"Enter fruit {i+1}: ")
    fruits_list.append(fruit)

print("Favorite fruits:", fruits_list)

# USER INPUT EXAMPLE - MARKS

print("\nEnter marks of 6 students:")
marks_list = []

for i in range(6):
    marks = int(input(f"Marks of student {i+1}: "))
    marks_list.append(marks)

print("All marks:", marks_list)

# Print marks with student number
for i in range(len(marks_list)):
    print(f"Marks of student {i+1} is {marks_list[i]}")

# Average marks
avg = sum(marks_list) / len(marks_list)
print("Average marks:", avg)

# Highest and lowest marks
print("Highest marks:", max(marks_list))
print("Lowest marks:", min(marks_list))
