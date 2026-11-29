# Program to demonstrate keyword and positional arguments

def divide(a, b):
    return a / b

print("Using keyword arguments:", divide(b=10, a=20))
print("Using positional arguments:", divide(10, 20))
