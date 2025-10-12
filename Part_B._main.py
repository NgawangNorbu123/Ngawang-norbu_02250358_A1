import random #random module is a built-in module in Python that provides functions to generate random numbers and make random selections
# 1 Guess Number Game
def guess_number_game():
    print("\n Im thinking of a number between 1 and 100 .....") 
    number_to_guess = random.randint(1, 100)#randint() is used to get a different random number each time the game is played 
    attempts = 0 #use attempts variable to count the number of guesses made by the player

    while True:
        try:
            guess = int(input("Guess the number: "))
            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue
        except ValueError:
            print("Invalid input! Please enter a valid number.")
            continue

        attempts += 1 # increases the attempts count by 1 each time the player makes a guess

        if guess < number_to_guess:
            print("Too low! Try again.")
        elif guess > number_to_guess:
            print("Too high! Try again.")
        else:
            print(f"correct! You guessed the number {number_to_guess} in {attempts} attempts.")
            break


# 2 Rock Paper Scissors Game 
def rock_paper_scissors():
    print("\nLet's play Rock, Paper, Scissors!")
    choices = ["rock", "paper", "scissors"]
    user_wins = 0
    computer_wins = 0

    while True: #we use loop here to play multiple rps rounds until the user types quit
        user_choice = input("Enter rock, paper, or scissors (or 'quit' to return to menu): ").strip().lower()
        
        if user_choice == "quit":
            print(f"\nFinal Score: You {user_wins} - Computer {computer_wins}")
            break
        if user_choice not in choices:
            print("Invalid choice! Please enter rock, paper, or scissors.")
            continue

        computer_choice = random.choice(choices)
        print(f"Computer chose {computer_choice}.")

        # Determine winner
        if user_choice == computer_choice:
            print("It's a tie!")
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "paper" and computer_choice == "rock") or \
             (user_choice == "scissors" and computer_choice == "paper"):
            print("You win this round!")
            user_wins += 1 #increases the users win counter
        else:
            print("Computer wins this round!")
            computer_wins += 1#increases the computers win counter


#Main Menu 
def main_menu():
    while True:
        print("\nSelect a game (1-3):")
        print("1. Guess Number Game")
        print("2. Rock Paper Scissors Game")
        print("3. Exit program")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            guess_number_game()
        elif choice == "2":
            rock_paper_scissors()
        elif choice == "3":
            print("Exiting program. Thanks!")
            break
        else:
            print("Invalid choice! Please enter the numbers 1, 2, or 3.")


if __name__ == "__main__": #this condtion prevents main_menu() from executing on import
    main_menu()