# Program to demonstrate break statement using for and while loops

print("Using for loop:")
for i in range(1, 6):
    if i == 4:
        break
    print(i)
print("Using while loop:")
i = 1
while i <= 5:
    if i == 4:
        break
    print(i)
    i += 1
