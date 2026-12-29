#scope
name = "Rahul"

def greet():
    age = 23
    print(name)
    print(age)

greet()

#local variable scope
#created under  function
#we can access this under the same function

def student_detail():
    name="krishna"
    age=23
    print(name)
    print(age)
student_detail()
#if we want to access outside the function #
#we will get    :NameError: name 'name' is not defined
#print(name)

"""why  error :Kyunki name function ke andar create hua tha. 
Function ke bahar Python ko ye variable available nahi hai."""
"""
Local variable ka rule
Inside function — Accessible
Outside function — Not accessible
"""


#same variable name in different functions

def function_one():
    name="rahul"
    print(name)
def funtion_two():
    name ="aman"
    print(name)
function_one()
funtion_two()

"""
Dono functions mein name variable hai, lekin dono independent local variables hain.

Ek function ka local variable dusre function ke local variable ko affect nahi karta.
"""


#GLOBAL VARIABLES

#Global variable woh variable hota hai jo function ke bahar create kiya jata hai.
#Isko program ke different functions ke andar access kiya ja sakta hai.


name ="rahul" #global variable
def greet():
    print("hello",name)
def welcome():
    print("welcome",name)
greet()
welcome()
print(name)


#eg 2  local and global variable with same name
print(" ")

name="rahul"   #global variable
def student():
    name="aaman"   #local variable#
    print(name)
student()
print(name)

"""
Jab function ke andar local aur global 
variable ka same naam hota hai, Python local variable ko priority deta hai
Is example mein:
- Function ke andar name = Aman
- Function ke bahar name = Rahul
Dono variables independent hain.
"""


#The global Keyword
count =10
def update_count():
    count =20
update_count()
print(count)


"""Tumne socha hoga ki output 20 aayega.

Lekin aisa nahi hua.

Why?

Python ne function ke andar ek naya local variable count create kar diya.

Global count change nahi hua."""

#soln

count = 10
def update_count():
    global count
    count = 20
update_count()
print(count)

"""
Python Scope Rules — LEGB Rule
Python variables ko search karne ke liye LEGB rule follow karta hai.

LEGB ka full form:
L — Local

Current function ke andar defined variables.

E — Enclosing

Outer function ke variables, jab nested functions hote hain.

G — Global

Module ke top-level variables.

B — Built-in

Python ke built-in names, jaise print(), len(), sum().
"""