# Program to check whether a three-digit number is an Armstrong number

n = int(input("Enter a three-digit number: "))
temp = n
total = 0
while temp > 0:
    d = temp % 10
    total += d * d * d
    temp //= 10
if 100 <= n <= 999 and total == n:
    print("Armstrong number")
else:
    print("Not an Armstrong number")
