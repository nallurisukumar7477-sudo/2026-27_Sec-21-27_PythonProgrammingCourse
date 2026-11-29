# Program to count lines, words and characters in a text file

try:
    file = open("sample.txt", "r")
    content = file.read()
    file.close()

    lines = content.splitlines()
    words = content.split()
    characters = len(content)

    print("Lines:", len(lines))
    print("Words:", len(words))
    print("Characters:", characters)
except FileNotFoundError:
    print("sample.txt file was not found")
