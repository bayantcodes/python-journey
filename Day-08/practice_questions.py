# ===================================
# Topic : Set Practice Questions
# Author: Bayant Kaur
# Day   : 08
# ===================================


# Q1. Create a set of numbers and add one new element.

numbers = {10, 20, 30, 40}
numbers.add(50)

print(numbers)


# Q2. Add multiple elements to a set using update().

numbers = {10, 20, 30}
numbers.update([40, 50, 60])

print(numbers)


# Q3. Remove a specific element using remove().

numbers = {10, 20, 30, 40, 50}
numbers.remove(30)

print(numbers)


# Q4. Remove an element using discard().
# Check that no error occurs if the element is absent.

numbers = {10, 20, 30, 40}
numbers.discard(100)

print(numbers)


# Q5. Remove an arbitrary element using pop().

numbers = {10, 20, 30, 40, 50}
numbers.pop()

print(numbers)


# Q6. Remove all elements from a set using clear().

numbers = {10, 20, 30, 40, 50}
numbers.clear()

print(numbers)


# Q7. Create a copy of a set using copy().

numbers = {10, 20, 30, 40, 50}

new_numbers = numbers.copy()

print(numbers)
print(new_numbers)


# Q8. Find the union of two sets using union()
# and the | operator.

A = {1, 2, 3}
B = {3, 4, 5}

print(A.union(B))
print(A | B)


# Q9. Find the common elements of two sets using
# intersection() and the & operator.

A = {1, 2, 3}
B = {3, 4, 5}

print(A.intersection(B))
print(A & B)


# Q10. Find elements present in A but not in B
# using difference() and the - operator.

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A.difference(B))
print(A - B)


# Q11. Find the elements that are present in either
# A or B but not common in both.

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A.symmetric_difference(B))
print(A ^ B)


# Q12. Check whether A is a subset of B.

A = {1, 2}
B = {1, 2, 3, 4}

print(A.issubset(B))
print(A <= B)


# Q13. Check whether B is a superset of A.

A = {1, 2}
B = {1, 2, 3, 4}

print(B.issuperset(A))
print(B >= A)


# Q14. Check whether two sets are disjoint.

A = {1, 2, 3}
B = {4, 5, 6}

print(A.isdisjoint(B))


# Q15. Create two sets and find the elements that
# are common in both sets.

A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

common = A.intersection(B)

print("Common Elements:", common)
