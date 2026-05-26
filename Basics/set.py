s = {1, 3, 3, 6, 7, 8, 6}
print(s)

s = {1, 2}
s.add(3)
print(s)

s.update([3, 7])
print(s)

s2 = s.copy()
print(s2)

s.remove(3)
print(s)

s.discard(10)
print(s)

print(s.pop())
print(s)

s.clear()
print(s)

a = {1, 2}
b = {2, 3}

print(a.union(b))
print(a.intersection(b))

a.intersection_update(b)
print(a)

a = {1, 2}
print(a.difference(b))

a.difference_update(b)
print(a)

a = {1, 2}
b = {2, 3}
print(a.symmetric_difference(b))

a.symmetric_difference_update(b)
print(a)

a = {1, 2}
b = {1, 2, 3}

print(a.issubset(b))
print(b.issuperset(a))
print(a.isdisjoint({4, 5}))

s = set()
for i in range(3):
    inp = int(input("enter number "))
    s.add(inp)
print(s, type(s))
