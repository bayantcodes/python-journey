# =================================
# Topic : File Handling Practice
# Author: Bayant Kaur
# Day   : 10
# =================================


# Question 1: Create a file and write student details.

with open("student.txt", "w") as file:
    file.write("Name: Bayant\n")
    file.write("Course: AIML\n")
    file.write("Year: 3rd")


# Question 2: Read and display file content.

with open("student.txt", "r") as file:
    content = file.read()
    print(content)


# Question 3: Count the number of lines in a file.

with open("student.txt", "r") as file:
    lines = file.readlines()
    print("Total Lines:", len(lines))


# Question 4: Search for a word in a file.

with open("student.txt", "r") as file:
    content = file.read()

word = "AIML"

if word in content:
    print("Word Found")
else:
    print("Word Not Found")


# Question 5: Append new data to an existing file.

with open("student.txt", "a") as file:
    file.write("\nStatus: Learning Python")

print("Data Added Successfully!")
