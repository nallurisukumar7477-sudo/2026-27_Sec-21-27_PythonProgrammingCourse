# Program to increment a global counter using the global keyword

counter = 0

def increment():
    global counter
    counter = counter + 1

increment()
increment()

print("Counter:", counter)
