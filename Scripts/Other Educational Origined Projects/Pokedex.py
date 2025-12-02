#Objective is to make the code look like the following:
#Entry Number: 25
#Name: Pikachu
#Type: Electric
#Description: It has small electric sacs on both its cheeks. If threatened, it looses electric charges from the sacs.
#Pikachu has already been caught!



class Pokemon:
  def __init__(self, entry, name, types, description, is_caught):
    self.entry = entry
    self.name = name
    self.types = types
    self.description = description
    self.is_caught = is_caught
  
  def speak(self):
    print(self.name + '!')
  
  def display_details(self):
    print('Entry Number:', self.entry)
    print('Name:', self.name)
    print('Type:', self.types)
    print('Description:', self.description)
    if (self.is_caught == True):
      print(self.name, 'has already been caught!')
    else:
      print(self.name, 'has not been caught!')

#We are putting the entry numbers as strings so the leading zero can also be printed. Integers in python dont retain leading zeros since they are not significant in numerical value.
pikachu = Pokemon('025', 'Pikachu', 'Electric', 'It has small electric sacs on both its cheeks. If threatened, it looses electric charges from the sacs.', False)

bulbasaur = Pokemon('0001', 'Bulbasaur', 'Grass', 'There is a plant seed on its back right from the day this Pokémon is born. The seed slowly grows larger.', True)

empoleon = Pokemon('0395', 'Empoleon', 'Water', 'It swims as fast as a jet boat. The edges of its wings are sharp and can slice apart drifting ice.', True)

#Testing display bulbasaur
bulbasaur.display_details()

#Testing display pikachu
pikachu.display_details()

#Testing speak
empoleon.speak()