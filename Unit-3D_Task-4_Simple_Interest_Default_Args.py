# Program to calculate simple interest using a default argument

def simple_interest(principal, time, rate=5):
    interest = (principal * time * rate) / 100
    return interest

print("Interest using default rate:", simple_interest(1000, 2))
print("Interest using given rate:", simple_interest(1000, 2, 8))
