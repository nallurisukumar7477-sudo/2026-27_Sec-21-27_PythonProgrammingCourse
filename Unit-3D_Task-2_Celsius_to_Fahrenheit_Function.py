# Program to convert Celsius to Fahrenheit using a function

def convert(celsius):
    fahrenheit = (celsius * 9 / 5) + 32
    return fahrenheit

c = float(input("Enter temperature in Celsius: "))
print("Temperature in Fahrenheit:", convert(c))
