#The map() function is used to apply a function to each item of an iterable (like list, tuple) and return a new iterator (map object).
l=[1,2,3,4,5]
square= lambda x:x*2
res=list(map(square,l))
print(res)

# filter() -> Select data
# Keeps only elements where condition is True
# Returns subset of original data

numbers = [1, 2, 3, 4, 5]

result = list(filter(lambda x: x % 2 == 0, numbers))
print(result)

# reduce() in Python
# reduce() is used to reduce a list to a single value by applying a function repeatedly.
from functools import reduce

numbers = [1, 2, 3, 4]

result = reduce(lambda x, y: x + y, numbers)
print(result)

