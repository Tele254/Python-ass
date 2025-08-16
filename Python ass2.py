import random

print("Welcome to the Number Guessing Game 🎲")

# Step 1: Computer picks a random number between 1 and 50
secret_number = random.randint(1, 50)

# Step 2: Keep asking the user until they guess correctly
while True:
    guess = int(input("Guess a number between 1 and 50: "))

    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print("🎉 Congratulations! You guessed it!")
        break