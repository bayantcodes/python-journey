
# =================================
# Topic : Multiple Exceptions
# Author: Bayant Kaur
# Day   : 11
# =================================

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2

except ValueError:
    print("Invalid input! Please enter numbers.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

else:
    print("Division Result:", result)

finally:
    print("Program completed.")
