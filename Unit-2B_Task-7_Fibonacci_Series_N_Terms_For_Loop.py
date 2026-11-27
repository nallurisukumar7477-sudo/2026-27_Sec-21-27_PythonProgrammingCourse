# Program to print Fibonacci series up to N terms using for loop

n = int(input("Enter number of terms: "))
a = 0
b = 1
for i in range(n):
    print(a, end=" ")
    a, b = (b, a + b)
