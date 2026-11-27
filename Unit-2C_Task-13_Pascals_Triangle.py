# Program to print Pascal's triangle

rows = int(input("Enter number of rows: "))
for i in range(rows):
    value = 1
    for j in range(rows - i - 1):
        print(" ", end=" ")
    for j in range(i + 1):
        print(value, end="   ")
        value = value * (i - j) // (j + 1)
    print()
