# A tuple is immutable (cannot be changed)
t = (1, 2, 3, 4)
for i in t:
    print(i)
    
# Check data type
print("Type of t:", type(t))

# Accessing elements
print("First element:", t[0])
print("Last element:", t[-1])

# Slicing
print("Slice [1:3]:", t[1:3])

# Tuple has only two built-in methods
print("Count of 3:", t.count(3))
print("Index of 4:", t.index(4))

# Length of tuple
print("Length:", len(t))

# Maximum and minimum
print("Maximum:", max(t))
print("Minimum:", min(t))

# Sum of all elements
print("Sum:", sum(t))

# Nested tuple
tup = ((1, 2), (3, 4), (5, 6))

# Access nested elements
print("Second tuple:", tup[1])
print("Element at tup[1][0]:", tup[1][0])

# Tuple unpacking
a, b, c, d = t
print("Unpacked values:", a, b, c, d)

# Tuple packing
t=1,2,3,4
print("Packed tuple:",t)

# Single-element tuple
single = (10,)
print("Single element tuple:", single)

# Tuple concatenation
new_t = t + (5, 6)
print("After concatenation:", new_t)

# Repetition
repeat_t = (1, 2) * 3
print("Repeated tuple:", repeat_t)
