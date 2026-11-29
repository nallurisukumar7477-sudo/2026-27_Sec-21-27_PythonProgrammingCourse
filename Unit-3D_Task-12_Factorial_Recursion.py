# Program to find factorial using recursion

def factorial(number):
    if number == 0 or number == 1:
        return 1
    return number * factorial(number - 1)

n = int(input("Enter a number: "))

if n < 0:
    print("Factorial is not defined for negative numbers")
else:
    print("Factorial:", factorial(n))
