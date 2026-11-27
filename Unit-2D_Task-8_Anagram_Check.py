# Program to check whether two strings are anagrams

first = input("Enter first string: ").lower().replace(" ", "")
second = input("Enter second string: ").lower().replace(" ", "")
if sorted(first) == sorted(second):
    print("Anagrams")
else:
    print("Not anagrams")
