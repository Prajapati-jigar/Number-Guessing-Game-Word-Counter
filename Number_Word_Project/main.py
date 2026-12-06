from number_game import number_guessing_game
from word_counter import word_counter

while True:

    print("\n================================")
    print("       PYTHON MINI PROJECT")
    print("================================")

    print("1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        number_guessing_game()

    elif choice == "2":

        word_counter()

    elif choice == "3":

        print("Thank You! Goodbye!")
        break

    else:

        print("Invalid Choice! Try Again.")