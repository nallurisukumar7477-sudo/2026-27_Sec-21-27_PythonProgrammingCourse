# Program to demonstrate try, except, else and finally

try:
    number = int(input("Enter a number: "))
except ValueError:
    print("Please enter an integer")
else:
    print("Square:", number * number)
finally:
    print("Program finished")
