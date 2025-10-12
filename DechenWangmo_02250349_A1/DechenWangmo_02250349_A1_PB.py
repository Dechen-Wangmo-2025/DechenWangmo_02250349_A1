import random   # This module helps the computer make random choices

# -------------------------------
# 🎯 GAME 1: Guess the Number
# -------------------------------
def guess_number():
    print("\n🔢 Welcome to the Number Guessing Game!")

    # Outer loop – lets you play again if you want
    while True:
        print("\nI'm thinking of a number between 1 and 100.")
        secret_number = random.randint(1, 100)  # Computer picks a random number
        attempts = 0  # To count how many guesses you make

        # Inner loop – keeps asking until you guess correctly
        while True:
            try:
                guess = int(input("Enter your guess: "))
                attempts += 1

                if guess < secret_number:
                    print("Too low! Try again.")
                elif guess > secret_number:
                    print("Too high! Try again.")
                else:
                    print(f"🎉 Awesome! You guessed the number {secret_number} in {attempts} attempts.")
                    break  # Exit inner loop after correct guess

            except ValueError:
                print("⚠️ Please enter a valid number.")

        # Ask if you want to play again
        play_again = input("Do you want to play Guess the Number again? (yes/no): ").lower()
        if play_again not in ['yes', 'y']:
            print("Returning to main menu...")
            break  # Exit the game and go back to menu


# -------------------------------
# ✊🖐✌ GAME 2: Rock, Paper, Scissors
# -------------------------------
def rock_paper_scissors():
    print("✊🖐✌ Welcome to Rock, Paper, Scissors!")
    print("Type 'rock', 'paper', or 'scissors' to play. Type 'quit' to stop.")

    options = ['rock', 'paper', 'scissors']

    # Game loop – keeps playing until you quit
    while True:
        user_choice = input("Enter your choice: ").lower()

        if user_choice == 'quit':
            print("Returning to main menu...")
            break

        if user_choice not in options:
            print("Invalid choice! Please type rock, paper, or scissors.")
            continue

        computer_choice = random.choice(options)
        print(f"Computer chose: {computer_choice}")

        # Decide who wins
        if user_choice == computer_choice:
            print("OH! It's a tie!")
        elif (
            (user_choice == 'rock' and computer_choice == 'scissors') or
            (user_choice == 'scissors' and computer_choice == 'paper') or
            (user_choice == 'paper' and computer_choice == 'rock')
        ):
            print("KO! You win!")
        else:
            print(" KO! Computer wins!")

def main_menu():
    while True:
        print("------------------------------------")
        print("WELCOME TO PYTHON GAME HUB")
        print("------------------------------------")
        print("Choose a game to play:")
        print("1. Guess the Number")
        print("2. Rock, Paper, Scissors")
        print("3. Quit")
        print("------------------------------------")

        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == '1':
            guess_number()
        elif choice == '2':
            rock_paper_scissors()
        elif choice == '3':
            print("Thanks for playing! See you next time!")
            break
        else:
            print("Invalid input! Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main_menu()
