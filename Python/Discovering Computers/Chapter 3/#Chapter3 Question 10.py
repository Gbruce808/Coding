#Chapter3 Question 10

# Money Counting Game

# Create a change-counting game that gets the user to enter the number of coins required to make exactly one dollar. 
# The program should prompt the user to enter the number of pennies, nickels, dimes, and quarters. 
# If the total value of the coins entered is equal to one dollar, the program should congratulate the user for winning the game. 
# Otherwise, the program should display a message indicating whether the amount entered was more than or less than one dollar.

get_denom = int(input("Please enter a number for the listed denomanations 1-Pennies, 2-Nickels, 3-dimes and 4-Quarters: "))


denom = 0
denomid = denom
pennies = (0.01)
nickels = (0.05)
dimes = (0.10)
quarters = (0.25)


if get_denom == 1:
    denom = pennies
    denomid = "Pennies"
elif get_denom == 2:
    denom = nickels
    denomid = "Nickels"
elif get_denom == 3:
    denom = dimes
    denomid = "Dimes"    
elif get_denom == 4:
    denom = quarters
    denomid = "Quarters"
else:
    print("You have made an invalid selection")

get_num_coins = int(input(f"How many {denomid} do you need to make a Dollar? "))
