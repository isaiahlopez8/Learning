import random

user_wins = 0
computer_wins = 0

#Creates a list to check all its possabilities.
options = ["rock", "paper", "scissors"]
# 0 = Rock 1 = Paper 2 = Scissors 

while True:
    user_input = input("Type Rock/Paper/Scissors or Q to quit: ").lower()
    if user_input == "q":
        #Breaks out of the while loop
        break

    #Checks to see if the user put anything other than what was asked.
    if user_input not in options:
        #Will go back and ask them the input question again.
        continue
    
    #This creates a choice for the computer.
    random_number = random.randint(0, 2)

    computer_pick = options[random_number]
    print("Computer picked", computer_pick + ".")

    if user_input == "rock" and computer_pick == "scissors":
        print("You won!")
        user_wins += 1

    elif user_input == "paper" and computer_pick == "rock":
        print("You won!")
        user_wins += 1
    
    elif user_input == "scissors" and computer_pick == "paper":
        print("You won!")
        user_wins += 1
    
    else:
        print("You Lost!")
        computer_wins += 1
        
print("You won", user_wins, "times." )
print("The computer won", computer_wins, "times.")
print("Goodbye!")