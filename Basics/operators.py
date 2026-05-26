# Variables
a = 5
b = 2
x = [1, 2, 3]
y = [1, 2, 3]
name = "Amna"

# 1️⃣ Arithmetic Operators
print("Arithmetic:")
print("a + b =", a + b)    # 7
print("a - b =", a - b)    # 3
print("a * b =", a * b)    # 10
print("a / b =", a / b)    # 2.5
print("a % b =", a % b)    # 1
print("a // b =", a // b)  # 2
print("a ** b =", a ** b)  # 25

# 2️⃣ Comparison Operators
print("\nComparison:")
print("a == b →", a == b)   # False
print("a != b →", a != b)   # True
print("a > b →", a > b)     # True
print("a < b →", a < b)     # False
print("a >= b →", a >= b)   # True
print("a <= b →", a <= b)   # False

# 3️⃣ Logical Operators
print("\nLogical:")
print("a > b and b > 0 →", a > b and b > 0)  # True
print("a < b or b > 0 →", a < b or b > 0)    # True
print("not(a > b) →", not(a > b))            # False

# 4️⃣ Assignment Operators
print("\nAssignment:")
c = 10
print("c =", c)      # 10
c += 2
print("c += 2 →", c) # 12
c -= 3
print("c -= 3 →", c) # 9
c *= 2
print("c *= 2 →", c) # 18
c /= 3
print("c /= 3 →", c) # 6.0

# 5️⃣ Membership Operators
print("\nMembership:")
print("'a' in name →", 'a' in name)       # True
print("'z' not in name →", 'z' not in name) # True

# 6️⃣ Identity Operators
print("\nIdentity:")
print("x is y →", x is y)       # False (different objects)
z = x
print("x is z →", x is z)       # True (same object)
print("x is not y →", x is not y) # True