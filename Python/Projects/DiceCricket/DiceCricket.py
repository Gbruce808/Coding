#import random to create the dice
import random

#Start with 2 players - namely player1 and player2.
print("Welcome to DiceCricket")

#Creating 2 player variables

#player1 = str(input("Enter your name player1: "))
#player2 = str(input("Enter your name player2: "))

#Create coin toss event, the player who rolls the highest value wins the toss

#Creating die roll function for coin toss

def roll_die():
    die_player1 = random.randint(1, 6)

#If statement 
player1_toss_val = str(input("please roll the die: y / n ?  " ))

if player1_toss_val == 'y':
    die_player1 = roll_die()  # Call the function and store the result
    print(f"You rolled a {die_player1}")
else:
    print("You chose not to roll the die.")

#The Toss winner choose to bat or bowl first
#Each player takes a turn rolling the dice
#When batter's turn, values 1 2 3 4 and 6 add to the total runs to the batter score 5 is a dot ball.
#When Bowler's turn, values 1 is 1 run 2 and 3 are dot balls 5 is 5 runs and 4 or 6 is a wicket.
#Batter will bat until all 10 wickets are lost or the over's are done
#Bowler will bowl until 20 overs have been bowled
#Innings are 20 overs long, 20 rolls for batter and 20 rolls for bowler
#If player batting second scores more run they win, if not they lose, if they lose all 10 wickets before achieving those runs, they lose