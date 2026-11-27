# Program to print a centered pyramid pattern of numbers

rows = int(input("Enter number of rows: "))
for i in range(1, rows + 1):
    for j in range(rows - i):
        print(" ", end=" ")
    for j in range(1, 2 * i):
        print(j, end=" ")
    print()
