import random

low = int(input("Enter lower range: "))
high = int(input("Enter upper range: "))
number = random.randint(low, high)
attempt = 0

while True:
    guess = int(input(f"Guess a number between {low} and {high}: "))
    attempt += 1
    if guess == number:
        print("You guessed it!")
        break
    elif guess < number:
        print("Too low!")
    else:
        print("Too high!")
