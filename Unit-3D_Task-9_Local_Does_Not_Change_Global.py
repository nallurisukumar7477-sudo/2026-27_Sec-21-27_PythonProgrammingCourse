# Program to show that a local variable does not change a global variable

number = 10

def show_number():
    number = 20
    print("Local number:", number)

show_number()
print("Global number:", number)
