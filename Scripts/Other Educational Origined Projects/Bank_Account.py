class BankAccount:
  def __init__(self, first_Name, last_Name, account_Id, account_Type, pin, balance):
    self.first_Name = first_Name
    self.last_Name = last_Name
    self.account_Id = account_Id
    self.account_Type = account_Type
    self.pin = pin
    self.balance = balance
  
  def deposit(self, amount):
    self.balance = self.balance + amount
    print(self.balance)
  
  def withdraw(self, amount):
    self.balance = self.balance - amount
    print(self.balance)

  def display_balance(self):
    print(self.balance)


isaiah = BankAccount('Isaiah', 'Lopez', 15555, 'Personal', 4555, 1250.75)

#First Test to check balance
isaiah.display_balance()

#Second Test to check deposit. Wow I'm so smart
isaiah.deposit(50.00)
