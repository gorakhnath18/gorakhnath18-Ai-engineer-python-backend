def greet(name):
    print("Hello,", name)

greet("Rahul")
greet("Aman")
greet("Priya")

def greet(name):  # name = parameter
    print("Hello", name)

greet("Aman")     # "Aman" = argument


#Function with one parameter
def square(number):
    result = number * number
    print(result)

square(5)
square(10)
square(20)

#Function with multiple parameters
def add(a, b):
    result = a + b
    print(result)

add(10, 20)
add(50, 100)
add(5, 15)

#student information
def student_details(name, age, college):
    print("Name:", name)
    print("Age:", age)
    print("College:", college)

student_details("Aman", 23, "NSUT")

#parameter with return 

def multiply(a, b):
    result = a * b
    return result

answer = multiply(10, 5)

print(answer)

#positional agrgument
def add(a, b):
    return a + b

print(add(10, 20))

def calculate_salary(basic_salary, bonus, deductions):
    final_salary = basic_salary + bonus - deductions
    return final_salary


result = calculate_salary(50000, 5000, 2000)

print("Final salary:", result)

def product_details(name, price, available):
    print("Product:", name)
    print("Price:", price)
    print("Available:", available)


product_details("Laptop", 55000, True)

#keyword agument
def introduce(name, age, profession):
    print("Name:", name)
    print("Age:", age)
    print("Profession:", profession)
introduce(
    profession="Software Developer",
    name="Aman",
    age=24
)
#Changing the order of keyword arguments
def laptop_details(brand, price, ram, storage):
    print("Brand:", brand)
    print("Price:", price)
    print("RAM:", ram)
    print("Storage:", storage)


laptop_details(
    storage="512GB SSD",
    ram="16GB",
    price=65000,
    brand="HP"
)


#default argument
def greet(name="Guest"):
    print("Welcome,", name)


# Uses the default value "Guest"
greet()

# Uses the given argument
greet("Gorakhnath")


"""What are variable-length arguments?
Variable-length arguments allow a function to accept a flexible number of arguments instead of requiring a fixed number."""


def add(*numbers):
    total = 0

    for num in numbers:
        total += num

    return total


print(add(10, 20))
print(add(10, 20, 30))
print(add(10, 20, 30, 40, 50))
"""
Notice something:
- First call: 2 arguments.
- Second call: 3 arguments.
- Third call: 5 arguments.
The same function handles all three.
"""

#*args
def add_numbers(*numbers):
    print("Arguments received:", numbers)

    total = 0
    for number in numbers:
        total = total + number

    return total


print(add_numbers(10, 20))
print(add_numbers(5, 15, 25, 35))
"""
What if you want to pass additional information such as department, city, experience, designation, etc.?

You would need to keep adding parameters.

Python provides **kwargs to solve this problem.

Definition: **kwargs allows a function to accept any number of keyword arguments. Python collects them into a dictionary.
"""
def employee_details(**kwargs):
    print(kwargs)

employee_details(
    name="Rahul",
    age=25,
    salary=75000,
    city="Hyderabad"
)