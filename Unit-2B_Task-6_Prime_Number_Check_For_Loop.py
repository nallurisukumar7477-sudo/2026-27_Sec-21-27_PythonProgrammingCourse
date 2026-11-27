# Program to check whether a number is prime using for loop

n = int(input("Enter a number between 1 and 100: "))
count = 0
for i in range(1, n + 1):
    if n % i == 0:
        count += 1
if n > 1 and count == 2:
    print("Prime number")
else:
    print("Not a prime number")
