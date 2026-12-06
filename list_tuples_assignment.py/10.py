# Task 10
a = [1, 2, 3]
b = [4, 5]

c = a + b

print(c, a)

a.extend(b)

print(a)

# + creates a new list without changing a.
# extend() adds the elements of b directly into a.