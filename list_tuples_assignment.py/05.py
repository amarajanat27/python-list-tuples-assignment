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