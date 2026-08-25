# ===================================
# Topic : Sets in Python
# Author: Bayant Kaur
# Day   : 08
# ===================================


# Creating a Set

numbers = {10, 20, 30, 40, 50}

print(numbers)


# Set with Duplicate Elements

numbers = {10, 20, 10, 30, 20}

print(numbers)
# Duplicate elements are automatically removed.


# Set with Different Data Types

data = {10, "Python", 20.5, True}

print(data)


# Empty Set

empty_set = set()

print(empty_set)
print(type(empty_set))


# Empty Dictionary vs Empty Set

empty_dict = {}

print(type(empty_dict))

empty_set = set()

print(type(empty_set))


# Set Does Not Support Indexing

numbers = {10, 20, 30, 40}

# print(numbers[0])
# This gives TypeError because sets do not support indexing.


# Set Does Not Support Slicing

# print(numbers[1:3])
# This gives TypeError because sets do not support slicing.


# Looping Through a Set

numbers = {10, 20, 30, 40}

for i in numbers:
    print(i)


# Checking Whether an Element Exists

numbers = {10, 20, 30, 40}

if 20 in numbers:
    print("20 is present")


# Set is Mutable

numbers = {10, 20, 30}

numbers.add(40)

print(numbers)


# Removing an Element

numbers.remove(20)

print(numbers)


# Converting List to Set

numbers = [10, 20, 10, 30, 20]

unique_numbers = set(numbers)

print(unique_numbers)


# Converting Set to List

numbers = {10, 20, 30}

numbers_list = list(numbers)

print(numbers_list)
