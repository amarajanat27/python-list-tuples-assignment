# Task 9
original = [10, 20, 30]

ref = original
c1 = original.copy()
c2 = list(original)
c3 = original[:]

original.append(40)
ref[0] = 99

print(original)
print(ref)
print(c1)
print(c2)
print(c3)

# ref changes because it refers to the same list as original.
# c1, c2 and c3 are separate copies.

