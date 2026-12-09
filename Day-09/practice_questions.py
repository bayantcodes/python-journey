
# Day 09 - Dictionary Practice Questions

# Q1. Create a dictionary of a student
student = {
    "name": "Bayant",
    "age": 20,
    "course": "AIML"
}
print(student)

# Q2. Add a new key
student["city"] = "Mohali"
print(student)

# Q3. Update student age
student["age"] = 21
print(student)

# Q4. Print all keys
for key in student.keys():
    print(key)

# Q5. Print all values
for value in student.values():
    print(value)

# Q6. Print keys and values
for key, value in student.items():
    print(key, value)

# Q7. Find students scoring above 70
marks = {
    "Aman": 85,
    "Riya": 75,
    "Simran": 60
}

for name, score in marks.items():
    if score > 70:
        print(name)

# Q8. Calculate total marks
total = 0

for score in marks.values():
    total = total + score

print("Total Marks:", total)
