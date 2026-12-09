

# Day 09 - Python Dictionaries

# 1. Creating a Dictionary
student = {
    "name": "Bayant",
    "age": 20,
    "course": "AIML"
}

print(student)


# 2. Accessing Dictionary Values
print(student["name"])
print(student.get("age"))


# 3. Adding New Items
student["city"] = "Mohali"
print(student)


# 4. Updating Values
student["age"] = 21
print(student)


# 5. Removing Items
student.pop("city")
print(student)


# 6. Checking if Key Exists
if "name" in student:
    print("Name exists")


# 7. Dictionary Length
print(len(student))
