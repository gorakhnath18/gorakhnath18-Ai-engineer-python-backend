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

#error handling and debugging
"""
Programs can encounter problems while running. 
Error handling helps a program respond to problems without stopping unexpectedly. 
Debugging is the process of finding and fixing mistakes in code.
"""

#exceptions
#An exception is an error that occurs while a program is running. For example, 
# #dividing by zero causes a ZeroDivisionError.


#number = 10 / 0

#try and  except
try:
    number=int(input("enter a number: "))
    result = 10/number
    print(result)
except ValueError:
    print("please enter a whole numebr")
except ZeroDivisionError:
    print("The number cannot be zero.")
finally:
    print("finished")


"""
- try contains code that might cause an exception.
- except handles a particular kind of exception.
- Different exceptions can have different handlers.
finally
The finally block runs whether an exception happened or not. It is often used for cleanup work.

"""
#finally runs after the try and except blocks.

#custom exception
#A custom exception is an exception that we define for a particular situation in our program.
class NegativeAgeError(Exception):
    pass
try:
    age = -2

    if age < 0:
        raise NegativeAgeError("Age cannot be negative.")

except NegativeAgeError as error:
    print(error)
#hello world
