# Program to store students in a nested dictionary

students = {
    1: {"name": "Ravi", "marks": 85},
    2: {"name": "Sita", "marks": 90},
    3: {"name": "Kiran", "marks": 78}
}

for roll_number, details in students.items():
    print("Roll number:", roll_number)
    print("Name:", details["name"])
    print("Marks:", details["marks"])
