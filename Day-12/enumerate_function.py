# =================================
# Topic : Enumerate Function
# Author: Bayant Kaur
# Day   : 12
# =================================

# Example 1: Basic enumerate()

fruits = ["Apple", "Mango", "Lichi", "C++"]

for index, fruit in enumerate(fruits):
    print(index, fruit)


# Example 2: Enumerate with Starting Index

students = ["Aman", "Riya", "Simran", "Rahul"]

for index, student in enumerate(students, start=1):
    print(index, student)
