# Import the Python random numbers module, so we can use it
impor  t random

# Generate a random number in the range of 1 to 10, assign to a variable called num
num = random.randint(1, 10)

# Ask the user to guess the number
guess = int(input("Guess a number between 1 and 10: "))

# Check whether the guess was correct
if guess == num:
    print("Correct! You guessed the right number.")
else:
    print(f"Incorrect! The number was {num}.")
