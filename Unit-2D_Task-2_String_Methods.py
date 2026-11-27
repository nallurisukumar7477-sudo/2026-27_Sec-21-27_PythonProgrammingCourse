# Program to demonstrate string methods

s = input("Enter a sentence: ")
print("Upper:", s.upper())
print("Lower:", s.lower())
print("Strip:", s.strip())
print("Split:", s.split())
print("Join:", "-".join(s.split()))
print("Replace:", s.replace("a", "@"))
print("Find:", s.find("a"))
