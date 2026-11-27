# Program to find the sum and average of N numbers using for loop

n = int(input("How many numbers? "))
total = 0
for i in range(n):
    total += float(input("Enter a number: "))
if n > 0:
    print("Sum =", total)
    print("Average =", total / n)
else:
    print("Enter at least one number")
