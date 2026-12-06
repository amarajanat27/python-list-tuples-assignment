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