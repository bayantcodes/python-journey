# =================================
# Topic : File Modes in Python
# Author: Bayant Kaur
# Day   : 10
# =================================


# Read Mode (r)

file = open("student.txt", "r")
print(file.read())
file.close()


# Write Mode (w)

file = open("student.txt", "w")
file.write("Learning Python")
file.close()


# Append Mode (a)

file = open("student.txt", "a")
file.write("\nLearning File Handling")
file.close()


# Exclusive Creation Mode (x)

file = open("new_file.txt", "x")
file.write("New file created!")
file.close()
