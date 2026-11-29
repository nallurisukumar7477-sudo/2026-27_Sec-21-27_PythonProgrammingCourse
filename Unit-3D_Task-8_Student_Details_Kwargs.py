# Program to display student name and subject marks using keyword arguments

def student_details(**details):
    for key, value in details.items():
        print(key, ":", value)

student_details(name="Ravi", Python=85, Maths=90, English=80)
