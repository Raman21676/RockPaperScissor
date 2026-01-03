import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
gamename = r'''
▗▄▄▖  ▗▄▖  ▗▄▄▖▗▖ ▗▖    ▗▄▄▖  ▗▄▖ ▗▄▄▖ ▗▄▄▄▖▗▄▄▖      ▗▄▄▖ ▗▄▄▖▗▄▄▄▖ ▗▄▄▖ ▗▄▄▖ ▗▄▖ ▗▄▄▖ 
▐▌ ▐▌▐▌ ▐▌▐▌   ▐▌▗▞▘    ▐▌ ▐▌▐▌ ▐▌▐▌ ▐▌▐▌   ▐▌ ▐▌    ▐▌   ▐▌     █  ▐▌   ▐▌   ▐▌ ▐▌▐▌ ▐▌
▐▛▀▚▖▐▌ ▐▌▐▌   ▐▛▚▖     ▐▛▀▘ ▐▛▀▜▌▐▛▀▘ ▐▛▀▀▘▐▛▀▚▖     ▝▀▚▖▐▌     █   ▝▀▚▖ ▝▀▚▖▐▌ ▐▌▐▛▀▚▖
▐▌ ▐▌▝▚▄▞▘▝▚▄▄▖▐▌ ▐▌    ▐▌   ▐▌ ▐▌▐▌   ▐▙▄▄▖▐▌ ▐▌    ▗▄▄▞▘▝▚▄▄▖▗▄█▄▖▗▄▄▞▘▗▄▄▞▘▝▚▄▞▘▐▌ ▐▌
                                                                                        
                                                                                        
                                                                                        
'''
print(gamename)
game_images = [rock, paper, scissors]
choices = ["rock", "paper", "scissors"]

restart = True

while restart:
    user_input = input("Choose: 1 for Rock, 2 for Paper, or 3 for Scissors:\n")

    if not user_input.isdigit():
        print("Invalid input! Please enter a number (1, 2, or 3).")
        continue

    # Convert input to an index (User types 1, but Python sees 0)
    user_choice = int(user_input) - 1

    if user_choice < 0 or user_choice > 2:
        print("That number isn't an option. You lose by default!")
    else:
        # Show User Choice
        print(f"You chose: {choices[user_choice]}")
        print(game_images[user_choice])

        # Computer Selection (randomly picks index 0, 1, or 2)
        computer_choice = random.randint(0, 2)
        print(f"Computer chose: {choices[computer_choice]}")
        print(game_images[computer_choice])

        # --- Comparison Logic ---
        # 0 is Rock, 1 is Paper, 2 is Scissors
        if user_choice == computer_choice:
            print("It's a draw!")
        elif (user_choice == 0 and computer_choice == 2) or \
                (user_choice == 1 and computer_choice == 0) or \
                (user_choice == 2 and computer_choice == 1):
            print(f"You win! {choices[user_choice].capitalize()} beats {choices[computer_choice]}.")
        else:
            print(f"You lose! {choices[computer_choice].capitalize()} beats {choices[user_choice]}.")

    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    if play_again != 'yes':
        restart = False
        print("Thanks for playing! See you next time.")