#Lambda Functions
"""
What is a Lambda Function?
A lambda function is a small, anonymous function in Python.
- Anonymous means a function without a traditional name.
- It is generally used for short operations.
- It is defined using the lambda keyword instead of def.
- It can accept multiple arguments.
- It contains only one expression.
- The result of that expression is automatically returned.

"""


#eg normal function
def square(number):
    return number*number
print(square(5))

#same function using lambda

square =lambda number :number*number
print(square(6))

"""Both functions perform exactly the same operation.

The difference is that lambda allows us to define a small function in a single expression."""

#lamda function syntax
#lambda argument:expression
#lambda	Keyword used to define a lambda function
#arguments	Input parameters accepted by the function
#expression	Operation performed by the function


#eg
add=lambda a,b:a+b
print(add(10,20))

#no arg
greet =lambda:"heelo broooo"
print(greet())

#with conditional expression
check=lambda number:"even"if number %2 ==0 else "odd"
print(check(527))
print(check(3456))

students = [
    {"name": "Rahul", "marks": 85},
    {"name": "Aman", "marks": 95},
    {"name": "Priya", "marks": 75},
    {"name": "Karan", "marks": 90}
]
students.sort(key=lambda student: student["marks"])

print(students)


#backend example: E-commerce products

products = [
    {"name": "Laptop", "price": 50000},
    {"name": "Mouse", "price": 500},
    {"name": "Keyboard", "price": 1500},
    {"name": "Monitor", "price": 12000}
]

products.sort(key=lambda product: product["price"])

print(products)

#lambda with map
number = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x * x, number))

print(squares)