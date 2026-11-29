# Program to handle ZeroDivisionError using try and except

try:
    result = 10 / 0
    print(result)
except ZeroDivisionError:
    print("Cannot divide by zero")
