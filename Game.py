import random

num = random.randint(1, 25)

for _ in range(5):
    guess = int(input("Guess a number between 1 and 25: "))
    # Add your if / elif / else checks here (with break on correct)
else:
    print(f"Out of guesses! The number was {num}.")
