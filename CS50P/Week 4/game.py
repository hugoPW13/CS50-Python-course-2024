import random

while True:
    try:
        level = int(input("Level: "))
        if level >= 1:
            break
    except ValueError:
        pass

name = random.randint(1, level)

while True:
    try:
        guess = int(input("Guess: "))
        if guess == name:
            print("Just right!")
            break
        elif guess < name:
            (print("Too small!"))
        else:
            (print("Too large!"))
    except ValueError:
        pass
