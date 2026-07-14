#Chapter3 Question 6.py

# Magic Dates

# The date June 10, 1960, is special because when it is written in the following format, the month times the day equals the year:

# 6/10/60

# Design a program that asks the user to enter a month (in numeric form), a day, and a two- digit year. 
# The program should then determine whether the month times the day equals the year. 
# If so, it should display a message saying the date is magic. Otherwise, it should display a message saying the date is not magic.

dd = int(input("enter the day of the month(1-31): "))
mm = int(input("Enter the month of the year(1-12): "))
yy = int(input("Enter the year:(00 - 99)"))

if (dd * mm) == yy:
    print("Its a magic date!")
else:
    print("Its not a magic date... ")