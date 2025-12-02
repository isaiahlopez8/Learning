#Slot machine program
import random

def play():
  symbols = ['🍒', '🍇', '🍉', '7️⃣']

  #Using .choices method to randomly pick 3 items from the list above
  results = random.choices(symbols, k=3)

  #Here the .join method helps us put the | symbol between each symbol
  print(' | '.join(results))

  #Here the .count method helps us see if all three results are the same
  if results.count('7️⃣') == 3:
    print('JackPot!!')
  else:
    print('Thanks for playing!\n')

#This is the start of the program and loop. First it plays the game once, than asks if you wish to play again. If you type N it will play the game and loop back again, asking if you want to play. Loop ends when you type n.
#While loop is stole from website. Uses .upper method to make sure the input matches. (Makes letter uppercase)
answer = ''
while answer.upper() != 'N':
  play()
  answer = input('Keep playing? (Y/N) ')

print('Thanks for playing!')