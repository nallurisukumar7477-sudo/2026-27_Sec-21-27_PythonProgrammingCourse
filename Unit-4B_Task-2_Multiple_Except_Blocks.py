# Program to handle ValueError and IndexError separately

numbers = [10, 20, 30]

try:
    index = int(input("Enter list index: "))
    print("Value:", numbers[index])
except ValueError:
    print("Please enter a valid integer")
except IndexError:
    print("Index is out of range")
