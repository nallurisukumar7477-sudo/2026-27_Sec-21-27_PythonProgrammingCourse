# Program to merge two dictionaries without changing the original

first = {"a": 1, "b": 2}
second = {"c": 3, "d": 4}

merged = first.copy()
merged.update(second)

print("First dictionary:", first)
print("Second dictionary:", second)
print("Merged dictionary:", merged)
