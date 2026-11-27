# Program to count the frequency of each character in a string

s = input("Enter a string: ")
checked = ""
for ch in s:
    if ch not in checked:
        count = 0
        for item in s:
            if item == ch:
                count += 1
        print(ch, ":", count)
        checked += ch
