"""
A function is a reusable block of code that performs a particular task.

Suppose you go to a restaurant and order food.

The process is:
1. You place an order.
2. The restaurant receives it.
3. The kitchen prepares the food.
4. The restaurant gives you the food.
You don't need to explain the entire cooking process every time you order. You simply request the food
A Python function works similarly.

You define the task once and execute it whenever required.

"""
#Why do we need functions?
"""
print("Welcome to Python")
print("Welcome to Python")
print("Welcome to Python")
print("Welcome to Python")
print("Welcome to Python")

Problems:
- Repeated code.
- Difficult to maintain.
- Changes require editing multiple places.
- Code becomes unnecessarily lengthy.
"""

#with function
def welcome():
    print("welcome to python")
welcome()
welcome()
welcome()
welcome()
welcome()


#syntax
"""
def    =  keyword used to define a function 
welcome= name of the function
() parenthesis
: indicates the egining of the function
welcome()  function call
"""
"""
logic of function
- Function definition = Creating a machine.
- Function call = Switching on the machine.
- Function body = Work performed by the machine.
"""

#can we create a function
def greet():
    print("hello! ")
def welcome():
    print("welcome to python")
def goodbye():
    print("goodbye")
greet()
welcome()
goodbye()

def create_user():
    print("User created")


def login_user():
    print("User logged in")


def logout_user():
    print("User logged out")
create_user()
login_user()
logout_user()
#Each function has a specific responsibility.
#Each function performs a separate task.




#Important rules for defining functions

#Rule 1: Function names should be meaningful.

def calculate_salary():
    pass
#good
def xyz():
    pass#bad
#Rule 2: Python is case-sensitive.
def greet():
    print("Hello")

greet()  # Works

# Greet()  # Error

#Rule 3: Function body requires indentation.
def greet():
    print("Hello")



    # Rule 4: Functions should generally perform one logical responsibility.


#practice



#Create a function called hello() that prints:
def hello():
    print("Hello Python I am learning functions Today is Day 9")
hello()
hello()
"""
Create three functions:
1. addition() prints the addition of 10 and 20.
2. subtraction() prints the subtraction of 50 and 20.
3. multiplication() prints the multiplication of 5 and 6.
Call all three functions.
"""
def addition():
    a=10
    b=20
    print(a+b)
def substraction():
    a=50
    b=20
    print(a-b)
def multiplication():
    a=10
    b=20
    print(a*b)
addition()
substraction()
multiplication()

#Create a function called student_details().
def student_details():
    """
    Display the student's personal and academic details.
    """
    print("Student Name: Gorakhnath")
    print("College: NSUT")
    print("Branch: Information Technology")
    print("Goal: AI Engineer")


student_details()


"""
Create a function called calculate_area().

It should calculate the area of a rectangle.

Formula:
Area = Length times Width


For now, use fixed values inside the function:
- Length = 20
- Width = 10
"""
def calculate_area():
    length=20
    width=10
    area_of_rectange=length*width
    print("area of rectangle:", area_of_rectange)
calculate_area()

#Predict the output without executing this code:

def first():
    print("A")

def second():
    print("B")

def third():
    print("C")

second()
first()
third()
first()


