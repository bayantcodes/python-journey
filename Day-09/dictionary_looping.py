
# Day 09 - Looping Through Dictionaries

student = {
    "name": "Bayant",
    "age": 20,
    "course": "AIML"
}

# 1. Loop Through Keys
for key in student:
    print(key)

# 2. Loop Through Values
for value in student.values():
    print(value)

# 3. Loop Through Key-Value Pairs
for key, value in student.items():
    print(key, value)

# 4. Dictionary with If Condition
marks = {
    "Aman": 85,
    "Riya": 75,
    "Simran": 60
}

for name, score in marks.items():
    if score > 70:
        print(name)
