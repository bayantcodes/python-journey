# =================================
# Topic : Reading Files in Python
# Author: Bayant Kaur
# Day   : 10
# =================================


# Creating Sample File

with open("student.txt", "w") as file:
    file.write("Bayant\n")
    file.write("AIML\n")
    file.write("Python")


# Reading Entire File

file = open("student.txt", "r")

content = file.read()
print(content)

file.close()


# Reading One Line

file = open("student.txt", "r")

line = file.readline()
print(line)

file.close()


# Reading All Lines

file = open("student.txt", "r")

lines = file.readlines()
print(lines)

file.close()
