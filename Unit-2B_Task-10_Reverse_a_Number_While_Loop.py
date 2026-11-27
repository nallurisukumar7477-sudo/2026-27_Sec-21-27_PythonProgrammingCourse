# Program to reverse a number using while loop

n = int(input("Enter a number: "))
sign = 1
if n < 0:
    sign = -1
n = abs(n)
rev = 0
while n > 0:
    rev = rev * 10 + n % 10
    n //= 10
print("Reversed number =", rev * sign)
