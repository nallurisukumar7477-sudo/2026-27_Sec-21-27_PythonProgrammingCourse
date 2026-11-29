# Program to copy content from sample.txt to copy.txt

try:
    source = open("sample.txt", "r")
    content = source.read()
    source.close()

    destination = open("copy.txt", "w")
    destination.write(content)
    destination.close()

    print("File copied successfully")
except FileNotFoundError:
    print("sample.txt file was not found")
