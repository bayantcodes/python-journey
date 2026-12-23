# =================================
# Topic : File Handling in Python
# Author: Bayant Kaur
# Day   : 10
# =================================


# Opening a File

file = open("student.txt", "w")

print("File opened successfully!")

file.close()


# Writing Data into a File

file = open("student.txt", "w")

file.write("Hello Python!")
file.close()


# Reading Data from a File

file = open("student.txt", "r")

content = file.read()

print(content)

file.close()


# Using with open()

with open("student.txt", "r") as file:
    content = file.read()
    print(content)

# File automatically closes after the with block.
