# =================================
# Topic : Exception Handling in Python
# Author: Bayant Kaur
# Day   : 11
# =================================

# Example 1: Basic try-except

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2

except ZeroDivisionError:
    print("Cannot divide by zero.")

except ValueError:
    print("Please enter valid numbers.")

else:
    print("Result:", result)

finally:
    print("Program completed.")
