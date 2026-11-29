# Program to find the sum using variable-length arguments

def total(*args):
    result = 0
    for number in args:
        result = result + number
    return result

print("Sum:", total(10, 20, 30, 40))
