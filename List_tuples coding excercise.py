# Excercise 1
#cities list
cities = ["Lahore", "Karachi", "Multan", "Quetta", "Peshawar"]

print(cities[0]) # first city
print(cities[-1]) # last city
print(cities[1:4]) # middle three cities
cities.reverse()
print(cities) # reversed list of cities



#Excercise 3
shopping = ["bread", "milk", "eggs"]

shopping.append("rice")
shopping.insert(1, "sugar")
shopping.remove("milk")
popped = shopping.pop()

print("popped item:", popped) # popped item
print("final shopping list:", shopping) # final shopping list



#Excercise 6
r = [1, 2, 3, 4, 5]

rotated = r[2:] + r[:2]
print(rotated)


# Excercise 7
a = [1, 2, 3]
b = a
c = a.copy()

a.append(4)

print("a =", a)
print("b =", b)
print("c =", c)


# b changes because it refers to the same list as a
# c does not change because copy() creates a seperate list


# Excercise 8
student = ("BSIT-12", "Sara", 88)

# unpacking

roll_number, name, marks = student

print(f"Roll Number: {roll_number}")
print(f"Name: {name}")
print(f"Marks: {marks}")

# step 2: try to change tuple value

# student[2] = 95
# error: 'tuple' object does not support item assignment

# step 3: convert tuple to list
student_list = list(student)
student_list[2] = 95  # now we can modify the list

# convert list back to tuple
student = tuple(student_list)

print("updated student tuple:", student)



# Excercise 9
votes = ("A", "B", "A", "C", "A", "B")

print("A =", votes.count("A")) # count of A
print("B =", votes.count("B")) # count of B
print("C =", votes.count("C")) # count of C

print("first C at index:", votes.index("C")) # first C at index



