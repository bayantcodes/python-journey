
# =================================
# Topic : Raise Keyword in Python
# Author: Bayant Kaur
# Day   : 11
# =================================

# Example 1: Age Validation

try:
    age = int(input("Enter your age: "))

    if age < 0:
        raise ValueError("Age cannot be negative.")

except ValueError as e:
    print("Error:", e)

else:
    print("Valid age.")

finally:
    print("Program completed.")
