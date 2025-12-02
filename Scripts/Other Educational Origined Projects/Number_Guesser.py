import random

top_of_range = input("Type a number: ")

#Checks to see if input number is a number
if top_of_range.isdigit():
    #This will turn the string "25" into an int 25. Inputs from users are considered strings.
    #int() turns the string into a integer.
    top_of_range = int(top_of_range)

    #Makes sure the number is bigger than 0
    if top_of_range <= 0:
        print("Please type a number larger than 0 next time.")
        quit()
else:
    print("Please type a number next time.")
    quit()

#Gives random_number a random number up to 11
random_number = random.randint(0, top_of_range)

#Adds a Guessing score
guesses = 0

while True:
    #Adds +1 guessing score for every time this loop is activated.
    guesses += 1

    user_guess = input("Make a guess: ")
    if user_guess.isdigit():
    #This will turn the string "25" into an int 25. Inputs from users are considered strings.
    #int() turns the string into a integer.
        user_guess = int(user_guess)
    else:
        print("Please type a number next time.")
        #Brings back to the top of the loop
        continue

    if user_guess == random_number:
        print("You got it!")
        #Takes us fully out of the loop
        break
    #elif is like the middle between the first if and the last else. Can have multiple elif statements.
    elif user_guess > random_number:
        print("You were above the number!")
    else:
         print("You were below the number!")


print("You got it in", guesses, "guesses")