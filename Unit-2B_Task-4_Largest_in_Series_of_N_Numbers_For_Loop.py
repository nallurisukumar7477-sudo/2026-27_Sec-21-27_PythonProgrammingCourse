# Program to find the largest number in a series using for loop

n = int(input("How many numbers? "))
if n > 0:
    largest = int(input("Enter a number: "))
    for i in range(n - 1):
        x = int(input("Enter a number: "))
        if x > largest:
            largest = x
    print("Largest number =", largest)
else:
    print("Enter at least one number")
