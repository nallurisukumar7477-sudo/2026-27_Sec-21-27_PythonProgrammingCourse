# Program to raise ValueError if age is negative

age = int(input("Enter your age: "))

try:
    if age < 0:
        raise ValueError("Age cannot be negative")
    print("Age:", age)
except ValueError as error:
    print(error)
