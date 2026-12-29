#*args
def add_numbers(*numbers):
    print("Arguments received:", numbers)

    total = 0
    for number in numbers:
        total = total + number

    return total


print(add_numbers(10, 20))
print(add_numbers(5, 15, 25, 35))