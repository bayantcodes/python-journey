
# Day 09 - Dictionary Methods

student = {
    "name": "Bayant",
    "age": 20,
    "course": "AIML"
}

# 1. get()
print(student.get("name"))

# 2. keys()
print(student.keys())

# 3. values()
print(student.values())

# 4. items()
print(student.items())

# 5. update()
student.update({"age": 21})
print(student)

# 6. pop()
student.pop("age")
print(student)

# 7. popitem()
student.popitem()
print(student)

# 8. copy()
new_student = student.copy()
print(new_student)

# 9. setdefault()
student.setdefault("city", "Mohali")
print(student)

# 10. clear()
new_student.clear()
print(new_student)
