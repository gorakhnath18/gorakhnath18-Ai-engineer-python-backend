#set
"""A set in Python is a collection of unique elements. It automatically removes duplicate values and does not maintain a guaranteed order
"""
numbers = {10, 20, 30, 10, 20}

print(numbers)
#creating a set
set1={}
set2=()
print(set1)
print(set2)
print(type(set1))
print(type(set2))
b = set()

print(type(b))

#adding an element
data = {10, "Python", 20.5, True}
print(data)
data.add(100)


print(data)
data.update([200,250])
print(data)

data.remove("Python")
print(data)
numbers = {10, 20, 30}

numbers.discard(10)

print(numbers)
numbers = {10, 20, 30}

x = numbers.pop()

print(x)
print(numbers)
numbers = {10, 20, 30}

numbers.clear()

print(numbers)  # set()

A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}
print(A|B)
print(A&B)
print(A-B)
print(B-A)
print(A ^ B)


numbers = frozenset([10, 20, 30])

print(numbers)

# numbers.add(40)  # Error