# Program to print numbers in a 3x3 grid using while-for nested loops

n = 1
i = 1
while i <= 3:
    for j in range(3):
        print(n, end=" ")
        n += 1
    print()
    i += 1
