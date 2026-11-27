# Program to count vowels, consonants, digits, and spaces in a string

s = input("Enter a string: ")
v = 0
c = 0
d = 0
sp = 0
for ch in s:
    if ch.lower() in "aeiou":
        v += 1
    elif ch.isalpha():
        c += 1
    elif ch.isdigit():
        d += 1
    elif ch == " ":
        sp += 1
print("Vowels =", v)
print("Consonants =", c)
print("Digits =", d)
print("Spaces =", sp)
