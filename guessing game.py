import random

def game():
    n = random.randint(1,100)
    attempt = 0

    while True:
        guess = int(input("Guess a number (1-100): "))
        attempt += 1
        if guess == n:
            print("You guessed it!", attempt, "attempts")
            break
        elif guess < n:
            print("Too low!")
        else:
            print("Too high!")

game()

