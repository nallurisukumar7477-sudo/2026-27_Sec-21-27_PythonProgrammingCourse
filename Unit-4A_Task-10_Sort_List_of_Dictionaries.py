# Program to sort student dictionaries by marks

students = [
    {"name": "Ravi", "marks": 85},
    {"name": "Sita", "marks": 92},
    {"name": "Kiran", "marks": 78}
]

ascending = sorted(students, key=lambda student: student["marks"])
descending = sorted(students, key=lambda student: student["marks"], reverse=True)

print("Ascending order:")
for student in ascending:
    print(student)

print("Descending order:")
for student in descending:
    print(student)
