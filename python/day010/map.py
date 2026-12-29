#The map() function is used to apply a function to every element of an iterable (such as a list, tuple, or string).
#Using a normal loop:
"""squares = []

for num in numbers:
    squares.append(num * num)

print(squares)"""

#Using map():
numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda num: num * num, numbers))

print(squares)