# Program to demonstrate dictionary methods

student = {"name": "Ravi", "age": 18, "course": "Python"}

print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())
print("Get name:", student.get("name"))

student.update({"age": 19})
print("After update:", student)

student.pop("course")
print("After pop:", student)
