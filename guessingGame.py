import random

secret = random.randint(1,10)
for i in range(3):
    guess = int(input("Welcome to the Guessing Game! Guess a number between 1 to 10 : "))

    if guess == secret:
        print("Your guess was correct!")
        break
    else:
        print("Wrong Guess! Try again")

print("Game Over!")
