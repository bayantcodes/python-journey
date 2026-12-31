# =================================
# Topic : Zip Function
# Author: Bayant Kaur
# Day   : 12
# =================================

# Example 1: Combining Two Lists

subjects = ["Python", "Java", "DBMS"]
marks = [90, 85, 88]

for subject, mark in zip(subjects, marks):
    print(subject, ":", mark)


# Example 2: Combining Three Lists

names = ["Aman", "Riya", "Simran"]
cities = ["Delhi", "Mumbai", "Chandigarh"]
grades = ["A", "B", "A"]

for name, city, grade in zip(names, cities, grades):
    print(name, city, grade)


# Example 3: Converting Zip Object into List

numbers = [1, 2, 3]
letters = ["A", "B", "C"]

result = list(zip(numbers, letters))

print(result)
