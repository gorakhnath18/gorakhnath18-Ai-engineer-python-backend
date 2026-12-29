import random
number = random.randint(1, 100)
guess = int(input("guess a number between 1 and 100: "))
counter = 1
while guess != number:
    if guess < number:
        print("higher")
    else:
        print("lower")
    guess = int(input("guess again: "))
    counter += 1
print("congratulations! you guessed the number." )
print("it took you" ,counter, "guesses.")