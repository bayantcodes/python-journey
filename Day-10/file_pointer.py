```python
# =================================
# Topic : File Pointer (tell & seek)
# Author: Bayant Kaur
# Day   : 10
# =================================


# Using tell()

file = open("student.txt", "r")

print(file.tell())

file.read(5)

print(file.tell())

file.close()


# Using seek()

file = open("student.txt", "r")

file.read(5)

file.seek(0)

print(file.read())

file.close()
```
