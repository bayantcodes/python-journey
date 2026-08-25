# ===================================
# Topic : Set Methods
# Author: Bayant Kaur
# Day   : 08
# ===================================


# add() - Adds one element

numbers = {10, 20, 30}

numbers.add(40)

print(numbers)


# update() - Adds multiple elements

numbers = {10, 20, 30}

numbers.update([40, 50, 60])

print(numbers)


# remove() - Removes a specific element

numbers = {10, 20, 30, 40}

numbers.remove(30)

print(numbers)


# discard() - Removes an element without
# giving an error if the element is absent

numbers = {10, 20, 30, 40}

numbers.discard(50)

print(numbers)


# pop() - Removes an arbitrary element

numbers = {10, 20, 30, 40}

numbers.pop()

print(numbers)


# clear() - Removes all elements

numbers = {10, 20, 30, 40}

numbers.clear()

print(numbers)


# copy() - Creates a copy of the set

numbers = {10, 20, 30, 40}

new_numbers = numbers.copy()

print(new_numbers)


# union() - Returns all unique elements

A = {1, 2, 3}
B = {3, 4, 5}

print(A.union(B))

# Union operator
print(A | B)


# intersection() - Returns common elements

print(A.intersection(B))

# Intersection operator
print(A & B)


# difference() - Returns elements present
# in A but not in B

print(A.difference(B))

# Difference operator
print(A - B)


# symmetric_difference() - Returns elements
# present in either set but not common in both

print(A.symmetric_difference(B))

# Symmetric difference operator
print(A ^ B)


# issubset() - Checks whether A is a subset of B

A = {1, 2}
B = {1, 2, 3, 4}

print(A.issubset(B))

# Subset operator
print(A <= B)


# issuperset() - Checks whether B contains A

print(B.issuperset(A))

# Superset operator
print(B >= A)


# isdisjoint() - Checks whether two sets
# have no common elements

A = {1, 2, 3}
B = {4, 5, 6}

print(A.isdisjoint(B))
