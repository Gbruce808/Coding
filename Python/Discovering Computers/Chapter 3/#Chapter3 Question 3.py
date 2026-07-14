#Chapter3 Question 3

# Quarter of the Year

# Write a program that asks the user for a month as a number between 1 and 12. 
# The program should display a message indicating whether the month is in the first quarter, the second quarter, the third quarter, or the fourth quarter of the year. 

# Following are the guidelines:
# •  If the user enters a number between 1 and 3, the month is in the first quarter.
# •  If the user enters a number between 4 and 6, the month is in the second quarter.
# •  If the user enters a number between 7 and 9, the month is in the third quarter.
# •  If the user enters a number between 10 and 12, the month is in the fourth quarter.
# •  If the number is not between 1 and 12, the program should display an error.

get_month = int(input("Please choose a month by numbers 1-12: "))
if get_month <= 0:
    print("ERROR: number not recognized")
elif get_month <= 3:
    print("This month is in the first quarter")
elif get_month <= 6:
    print("This month is in the second quarter")
elif get_month <= 9:
    print("This month is in the third quarter")
elif get_month <= 12:
    print("this month is in the fourth quarter") 
else:
    print("ERROR: number not recognized")
    
