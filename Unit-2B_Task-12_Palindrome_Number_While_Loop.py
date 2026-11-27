# Program to check whether a number is a palindrome using while loop

n = int(input("Enter a number: "))
temp = n
rev = 0
while temp > 0:
    rev = rev * 10 + temp % 10
    temp //= 10
if n >= 0 and n == rev:
    print("Palindrome number")
else:
    print("Not a palindrome number")
