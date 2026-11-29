# Program to read and display the content of sample.txt

try:
    file = open("sample.txt", "r")
    content = file.read()
    print(content)
    file.close()
except FileNotFoundError:
    print("sample.txt file was not found")
