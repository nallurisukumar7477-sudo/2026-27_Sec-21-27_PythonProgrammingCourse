# Program to check whether a string is a palindrome

s = input("Enter a string: ").lower().replace(" ", "")
if s == s[::-1]:
    print("Palindrome string")
else:
    print("Not a palindrome string")
