#Point of this quiz game is to ask the user a bunch of
# questions and if they give us the right answer to the
# questions we will add 1 to score. At the end the points
# will be printed.

#==========================================================
print ("Welcome to my computer quiz!")

#Asks the user to type something into console
playing = input("Do you want to play? ")

#.lower command converts all provided answers to lowercase
if playing.lower() != "yes":
    #Immidiatly terminates program
    quit()

print("Okay! Let's play :)")
score = 0

#===========================================================
#Asks Questions
#Able to use the same variable since the we are done using the answer from the first, it doesnt matter to use it again.

answer = input("What does CPU stand for? ")
if answer.lower() == "central processing unit":
    print("Correct!")
    #Adds +1 to whatever the score is
    score += 1
else:
    print("Incorrect!")

answer = input("What does GPU stand for? ")
if answer.lower() == "graphics processing unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What does RAM stand for? ")
if answer.lower() == "random access memory":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What does PSU stand for? ")
if answer.lower() == "power supply unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

#str() converts the value into a string
print("You got " + str(score) + " questions correct!")
#This way gives a percentage score. (((score/"ammount of questions") * 100) + "%")
print("You got " + str(((score/4) * 100) + "%") + " questions correct!")
#========================================================

