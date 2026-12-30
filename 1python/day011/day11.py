#Iterators and generators

#iterator
#An iterator is an object that gives us one item at a time from a collection, such as a list.


numbers=[10,12,13,34]
numbers_iterator=iter(numbers)
print(next(numbers_iterator))
print(next(numbers_iterator))
print(next(numbers_iterator))
print(next(numbers_iterator))
#for loop handles this automatically


#generator
#A generator is a simple way to create an iterator. 
#It produces values one at a time instead of storing all of them at once.

#A generator function uses the yield keyword:
def count_to_three():
    yield 1
    yield 2
    yield 3
for number in count_to_three():
    print(number)
squares = (number * number for number in range(4))
for square in squares:
    print(square)

#Shallow vs deep copy
#Shallow Copy
# shallow copy creates a new outer object, but its nested objects are still shared with the original.
original = [[1, 2], [3, 4]]
shallow = original.copy()
shallow[0][0]=99
print(original)#[[99, 2], [3, 4]]

#deep copy
import copy 
original = [[1, 2], [3, 4]]
deep = copy.deepcopy(original)
deep[0][0] = 99
print(original)  # [[1, 2], [3, 4]]
print(deep)      # [[99, 2], [3, 4]]
"""
When to Use Each
Use a shallow copy when the object has no nested mutable objects, or when you want nested objects to remain shared.

Use a deep copy when you need the original and the copy to be independent, including their nested objects.
"""
