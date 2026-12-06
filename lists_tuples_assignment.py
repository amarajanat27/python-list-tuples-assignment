# Task 1
fruits = ["mango", "guava", "banana", "apple", "orange", "grapes", "peach"]

print(type(fruits), len(fruits))
print(fruits[0], fruits[-2])
print(fruits[1:4])
print(fruits[:3])
print(fruits[4:])
print(fruits[-3:-1])


# Task 2
student = ["Hamza", 20, True, 3.45]

print(student)

print(type(student[0]), type(student[1]), type(student[2]), type(student[3]))

cities = list(("Lahore", "Multan", "Quetta"))

print(cities, type(cities))


# Task 3
cities = ["Lahore", "Multan", "Quetta"]

print("Multan" in cities, "Sialkot" in cities, "Sialkot" not in cities)


# Task 4
colors = ["red", "green", "blue", "yellow", "black"]

colors[1] = "white"
print(colors)

colors[2:4] = ["pink", "purple"]
print(colors)

colors[1:2] = ["gold", "silver"]
print(colors)

colors[0:3] = ["orange"]
print(colors)


# Task 5
subjects = ["English", "Maths"]

subjects.append("Physics")
print(subjects)

subjects.insert(1, "Urdu")
print(subjects)

subjects.extend(("Chemistry", "Biology"))
print(subjects)

subjects.extend(["Computer"])
print(subjects, len(subjects))


# Task 6
items = ["pen", "pencil", "eraser", "pen", "ruler", "sharpener"]

items.remove("pen")
print(items)

popped = items.pop(2)
print(popped, items)

popped = items.pop()
print(popped, items)

del items[0]
print(items)

items.clear()
print(items, len(items))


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


# Task 8
grades = ["A", "B", "A", "C", "B", "A", "D"]

print(grades.count("A"), grades.count("B"), grades.count("F"))

print(grades.index("C"), grades.index("B"))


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


# Task 10
a = [1, 2, 3]
b = [4, 5]

c = a + b

print(c, a)

a.extend(b)

print(a)

# + creates a new list without changing a.
# extend() adds the elements of b directly into a.


# Task 11
days = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")

print(len(days), type(days))
print(days[0], days[-1])
print(days[1:5])
print(days[-2:])
print(days[:3])
print("Sat" in days, "Holiday" in days)


# Task 12
a1 = ("Pakistan")
a2 = ("Pakistan",)

print(type(a1), type(a2))

# a1 is a string because it has no comma.
# a2 is a tuple because it has a comma.

students = tuple(["Ali", "Sara"])

print(students, type(students))


# Task 13
prices = (250, 400, 150)

# prices[0] = 300
# Error: TypeError: 'tuple' object does not support item assignment

# Step 2: Convert tuple into list
price_list = list(prices)
price_list[0] = 300
prices = tuple(price_list)

print(prices)

# Step 3: Add 500
prices += (500,)

print(prices)

# Step 4: Remove 400
price_list = list(prices)
price_list.remove(400)
prices = tuple(price_list)

print(prices)


# Task 14
point = (3, 7)

x, y = point

print(x, y)

info = ("Ayesha", 21, "Lahore", "BSCS", 3.6)

name, age, *rest = info

print(name, age, rest)

first, *middle, last = (1, 2, 3, 4, 5, 6)

print(first, middle, last)


# Task 15
t1 = ("a", "b")
t2 = (1, 2, 3)

print(t1 + t2, t1 * 3, len(t1 * 3))

scores = (5, 8, 5, 9, 5, 7, 8)

print(scores.count(5), scores.count(8), scores.index(9), scores.index(8))


# Task 16
stock = ["rice", "sugar", "flour"]
rates = (180, 160, 120)

# Step 1
stock.append("oil")
rates += (550,)

print(stock, rates, len(stock) == len(rates))

# Step 2: Sort a list copy of rates
rate_list = list(rates)
rate_list.sort()

print(rate_list[-1], rate_list[0])

# Step 3: Sort a copy of stock
stock_copy = stock.copy()
stock_copy.sort()

print(stock_copy, stock)


# Task 17
nums = [10, 20, 30, 40, 50]

first, *middle, last = nums

nums = [last] + middle + [first]

print(nums)


# Task 18
record = ("BSCS-07", "Bilal", (78, 85, 90))

roll, name, marks = record

# Convert marks tuple into a list
marks = list(marks)

# Add a new mark
marks.append(88)

# Sort from highest to lowest
marks.sort(reverse=True)

print(roll, name, marks, marks[0], len(marks))


