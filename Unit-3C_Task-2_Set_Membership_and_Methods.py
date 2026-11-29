# Program to demonstrate set membership testing and methods

numbers = {10, 20, 30}

print("Original set:", numbers)
print("Is 20 present?", 20 in numbers)

numbers.add(40)
print("After add:", numbers)

numbers.remove(20)
print("After remove:", numbers)

numbers.discard(50)
print("After discard:", numbers)
