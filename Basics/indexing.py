# String for practice
s = "Python"

print("String:", s)
print("Length:", len(s))

print("\nPositive Indexing")
print("s[0] =", s[0])   # first character
print("s[1] =", s[1])
print("s[2] =", s[2])
print("s[3] =", s[3])
print("s[4] =", s[4])
print("s[5] =", s[5])   # last character

print("\nNegative Indexing")
print("s[-1] =", s[-1])   # last character
print("s[-2] =", s[-2])
print("s[-3] =", s[-3])
print("s[-4] =", s[-4])
print("s[-5] =", s[-5])
print("s[-6] =", s[-6])   # first character

print("\nSpecial Important Cases")
print("First character:", s[0])
print("Last character:", s[-1])
print("Second last:", s[-2])
print("Middle character:", s[3])

print("\n-Using len()")
print("Last using len:", s[len(s)-1])

print("\n-Boolean Indexing")
print("s[True] =", s[True])     # True = 1
print("s[False] =", s[False])   # False = 0

print("\nVariable Indexing")
i = 2
print("Character at index", i, "=", s[i])

print("\nSpace Indexing Example")
s2 = "Hi Amna"
print("String:", s2)
print("Space at index 2 ->", repr(s2[2]))

print("\nNumber Character Indexing")
s3 = "12345"
print("s3[2] =", s3[2])

print("\nSpecial Character Indexing")
s4 = "A@1#"
print("s4[1] =", s4[1])

print("\nError Cases (handled safely)")
try:
    print(s[10])
except IndexError:
    print("Error: Index out of range")

try:
    print(s[-10])
except IndexError:
    print("Error: Negative index out of range")

try:
    empty = ""
    print(empty[0])
except IndexError:
    print("Error: Empty string has no index")

'''
s[::-1]      # reverse
s[::2]       # alternate chars
s[1:5:-1]    # empty
s[5:1:-1]    # reverse part
s[0:100]     # safe
s[::0]       # error ,step not be zero
'''

# Base string
s = "Python"

print("String:", s)

print("\nCase 1: Normal Slice")
print("s[1:4] =", s[1:4])   # yth

print("\nCase 2: Missing Start")
print("s[:4] =", s[:4])     # Pyth

print("\nCase 3: Missing Stop")
print("s[2:] =", s[2:])     # thon

print("\nCase 4: Missing Both")
print("s[:] =", s[:])       # Python

print("\nCase 5: Step = 2")
print("s[::2] =", s[::2])   # Pto

print("\nCase 6: Reverse String")
print("s[::-1] =", s[::-1]) # nohtyP

print("\nCase 7: Reverse with Step -2")
print("s[::-2] =", s[::-2]) # nhy

print("\nCase 8: 1:5:-1 (Empty)")
print("s[1:5:-1] =", s[1:5:-1])  # empty

print("\nCase 9: Reverse Part")
print("s[5:1:-1] =", s[5:1:-1])  # noht

print("\nCase 10: Start > Stop Positive Step")
print("s[4:1] =", s[4:1])        # empty

print("\nCase 11: Out-of-Range")
print("s[0:100] =", s[0:100])    # Python

print("\nCase 12: Negative Out-of-Range")
print("s[-100:3] =", s[-100:3])  # Pyt

print("\nCase 13: Both Out-of-Range")
print("s[-100:100] =", s[-100:100])  # Python

print("\nCase 14: Empty Slice ---")
print("s[3:3] =", s[3:3])        # empty

print("\nCase 15: Negative Start & Stop")
print("s[-4:-1] =", s[-4:-1])    # tho

print("\nError Case: Step Cannot Be Zero")
try:
    print(s[::0])
except ValueError as e:
    print("Error:", e)