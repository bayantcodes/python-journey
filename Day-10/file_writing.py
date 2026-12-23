# =================================
# Topic : Writing Files in Python
# Author: Bayant Kaur
# Day   : 10
# =================================


# Writing Data using write()

file = open("student.txt", "w")

file.write("Bayant Kaur")
file.close()


# Writing Multiple Lines

file = open("student.txt", "w")

file.write("Python\n")
file.write("Machine Learning\n")
file.write("Artificial Intelligence")

file.close()


# Appending Data using append mode

file = open("student.txt", "a")

file.write("\nData Science")

file.close()


# Writing Multiple Strings using writelines()

subjects = ["Python\n", "Java\n", "DBMS\n"]

file = open("subjects.txt", "w")

file.writelines(subjects)

file.close()
