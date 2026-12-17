
from random import randint

guess = randint(1, 10)
counter = 1
trials = 3

print("Welcome to DESNEY guessing game")
print("To achieve maximum experience, follow the instructions carefully")
print("Pick any number of your choice between 1 - 10")

while counter <= trials:
    choice = input("Enter your guess: ")

    try:
        choice = int(choice)
    except ValueError:
        print("Integers only")
        continue

    if choice < 1 or choice > 10:
        print("Choose a number between 1 and 10")
        continue

    if choice < guess:
        print("You're below the guess")
    elif choice > guess:
        print("You're above the guess")
    else:
        print("You've guessed correctly!")
        print("Would you like to continue (y/n)?")

        vchoice = input("Enter your choice: ").lower()

        if vchoice == "y":
            guess = randint(1, 10)
            counter = 0
            print("Welcome to a new round!")
        else:
            print("Thanks for playing!")
            break

    counter += 1

if counter > trials:
    print("Game over! The correct number was", guess)

