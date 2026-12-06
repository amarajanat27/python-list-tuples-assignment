# Task 7
numbers = [42, 7, 19, 88, 3, 56]

numbers.sort()
print(numbers)

numbers.sort(reverse=True)
print(numbers)

names = ["zara", "Ali", "bilal", "Hina"]

names.sort()
print(names)

names.sort(key=str.lower)
print(names)

names.reverse()
print(names)

# Hina came before bilal because uppercase letters
# have smaller character codes than lowercase letters.
