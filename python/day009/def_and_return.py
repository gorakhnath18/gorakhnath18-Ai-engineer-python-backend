"""def calculate_salary():
    salary = 75000
    bonus = 5000
    total = salary + bonus
    print(total)


calculate_salary()
"""
def calculate_salary():
    salary = 75000
    bonus = 5000

    return salary + bonus


result = calculate_salary()

print(result)
"""
What happened?
- Function calculated the salary.
- return sent the result back.
- The result was stored in the result variable.
- print() displayed the result.
"""
def get_age():
    return 23

age = get_age()
print(age)

def is_adult(age):
    return age >= 18

print(is_adult(23))
print(is_adult(15))
def get_name():
    return "Rahul"

name = get_name()
print(name)
def get_skills():
    return ["Python", "Java", "SQL", "React"]

skills = get_skills()

print(skills)
def get_employee():
    return {
        "name": "Rahul",
        "salary": 75000,
        "role": "Developer"
    }

employee = get_employee()

print(employee)


"""
Exercise 1: Addition Function

Create a function named add_numbers().

Requirements:
- Take two numbers.
- Add them.
- Return the result.
- Store the returned result in a variable.
- Print the variable.
"""
def add_numbers():
    a=4
    b=10
    return a+b
print(add_numbers())


"""
Exercise 2: Calculate Age

Create a function called calculate_age().

Requirements:
- Take birth year as an argument.
- Calculate the age using 2026 as the current year.
- Return the age.
"""
def calculate_age(birth_year):
    current_year = 2026
    age = current_year - birth_year
    return age


print(calculate_age(2004))