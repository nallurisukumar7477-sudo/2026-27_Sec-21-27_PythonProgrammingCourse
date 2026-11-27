# Program to demonstrate continue statement using for and while loops

print("Using for loop:")
for i in range(1, 6):
    if i == 3:
        continue
    print(i)
print("Using while loop:")
i = 1
while i <= 5:
    if i == 3:
        i += 1
        continue
    print(i)
    i += 1
