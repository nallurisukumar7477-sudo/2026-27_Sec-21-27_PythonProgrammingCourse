# Program to raise InvalidSpeedError for speed outside 0 to 120

class InvalidSpeedError(Exception):
    pass

speed = int(input("Enter vehicle speed: "))

try:
    if speed < 0 or speed > 120:
        raise InvalidSpeedError("Speed must be between 0 and 120 km/h")
    print("Valid speed:", speed)
except InvalidSpeedError as error:
    print(error)
