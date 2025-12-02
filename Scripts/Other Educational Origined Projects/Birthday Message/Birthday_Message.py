import datetime, bday_messages

def date1 ():
    return datetime.datetime.today()
    
def date2 ():
   return datetime.datetime(2024, 7, 11)

today = date1()
next_birthday = date2()

days_away = (next_birthday - today).days
#The .days attribute is used to extract the number of days from a timedelta object in Python.
#The expression (next_birthday - today) calculates the difference between two datetime objects, next_birthday and today. This operation results in a timedelta object. A timedelta object represents a duration, the difference between two dates or times, and it has three attributes: days, seconds, and microseconds.
#When you are interested in knowing the number of days between two dates, you use the .days attribute of the resulting timedelta object. This attribute gives you the difference in whole days.

if today == next_birthday:
    print(bday_messages.random_message())
else:
    print (f'My next birthday is {days_away} days away!')