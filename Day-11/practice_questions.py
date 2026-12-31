# =================================
# Topic : Exception Handling Practice
# Author: Bayant Kaur
# Day   : 11
# =================================


# Q1. Student Marks Validator

try:
    marks = int(input("Enter marks: "))

    if marks < 0 or marks > 100:
        raise ValueError("Invalid marks!")

    print("Marks:", marks)

except ValueError as e:
    print(e)


# Q2. Age Validator

try:
    age = int(input("Enter your age: "))

    if age < 0:
        raise ValueError("Age cannot be negative.")

    print("Age:", age)

except ValueError as e:
    print(e)


# Q3. Calculator with Multiple Exceptions

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2

except ValueError:
    print("Please enter valid numbers.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

else:
    print("Result:", result)

finally:
    print("Calculator closed.")


# Q4. List Index Handling

try:
    numbers = [10, 20, 30, 40]

    index = int(input("Enter list index: "))

    print("Element:", numbers[index])

except IndexError:
    print("Invalid list index.")

except ValueError:
    print("Please enter a valid integer.")


# Q5. Dictionary Key Handling

try:
    student = {
        "name": "Bayant",
        "age": 21,
        "course": "AIML"
    }

    key = input("Enter dictionary key: ")

    print("Value:", student[key])

except KeyError:
    print("Key not found in dictionary.")
