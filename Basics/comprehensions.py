# list comprehension

nums=[1,2,3,4,5,6]
squares=[x*x for x in nums]
print(squares)

nature=[x for x in nums if x%2==0]
print(f"even numbers: {nature}")


result = ["even" if x % 2 == 0 else "odd" for x in range(5)]
print(result)


chars = [ch.upper() for ch in "amna"]
print(chars)


pairs = [(i, j) for i in range(2) for j in range(3)]
print(pairs)

# Dictionary Comprehension
# {key_expression: value_expression for item in iterable if condition}

d = {x: x*x for x in range(5)}
print(d)


d = {x: "even" if x % 2 == 0 else "odd" for x in range(5)}
print(d)


names = ["amna", "ali", "hira"]
d = {name: len(name) for name in names}
print(d)

d = {x: x*x for x in range(10) if x % 2 == 0}
print(d)

# Set Comprehension

s = {x*x for x in range(5)}
print(s)


s = {x for x in [1,2,2,3,3,4]}
print(s)


# Generator Comprehension  This does NOT store all values in memory (very important for large data)

g = (x*x for x in range(5))
print(g)

for i in g:
    print(i)


"""
Type	      Syntax_Output     Type	     Memory

List	        []	            list	      High
Dict	       {k:v}	      dictionary	  Medium
Set	            {}	            set	          Medium
Generator	    ()	          generator	      Low

"""