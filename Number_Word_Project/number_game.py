import random

def number_guessing_game():

    print("\n===== NUMBER GUESSING GAME =====")

    secret_number = random.randint(1, 100)
    attempts = 0

    print("Guess a number between 1 and 100")

    while True:

        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < secret_number:
                print("Too Low! Try Again.")

            elif guess > secret_number:
                print("Too High! Try Again.")

            else:
                print("\nCongratulations! You Won!")
                print("Correct Number:", secret_number)
                print("Total Attempts:", attempts)
                break

        except ValueError:
            print("Please enter a valid number!")