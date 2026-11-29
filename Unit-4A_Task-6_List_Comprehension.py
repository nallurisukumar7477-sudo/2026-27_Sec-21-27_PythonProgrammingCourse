# Program to create squares and even numbers using list comprehension

squares = [number * number for number in range(1, 11)]
even_numbers = [number for number in range(1, 21) if number % 2 == 0]

print("Squares from 1 to 10:", squares)
print("Even numbers:", even_numbers)
