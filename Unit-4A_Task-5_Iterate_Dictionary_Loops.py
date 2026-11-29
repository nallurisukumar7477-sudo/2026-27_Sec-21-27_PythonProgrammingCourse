# Program to print keys, values and items using loops

marks = {"Python": 90, "Maths": 85, "English": 80}

print("Keys:")
for subject in marks:
    print(subject)

print("Values:")
for mark in marks.values():
    print(mark)

print("Items:")
for subject, mark in marks.items():
    print(subject, mark)
