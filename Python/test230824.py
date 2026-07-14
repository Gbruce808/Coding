
quit_game = False                                                                                           
round_number = 0                                                                                        

#The main function "main_func" is to load the main menu "main_menu".

def main_func():
    global quit_game
    main_menu()

#The main menu "main_menu" welcomes the players and prompts to start the game by typing "y", calling the start_game function  or quitting the game by typing "no"
#If the player enters anything other than Y or N they'll be promted to choose Y or N again.

def main_menu():
    while True:
        print("Welcome to HUNTED SOULS ver1.0")    
        start_init = str.lower(input("Would you like to start the hunt? : "))
        if start_init == "n":
            print('Exiting game')
            break
        elif start_init == "y":
            start_game() 
        else:
            print("Y or N?")

#The start_game function will initiate the game by calling the round_count function.             
def start_game():
    round_count()
    #getnumra()
    #cal_round()
                                                                                                
#The round_count function handles each of the 5 rounds within the game by 
def round_count():
    print(f"Round, {round_number + 1} ")
    getnumra()
    
    #cal_round()

def getnumra():
    while True:
        try:
            player1_inputA = int(input("Player 1, please choose a number to hide, from 1 - 9... "))
            if 10 >= player1_inputA <= 0:
                print("Number must be between 1 - 9, please try again.")
            else:
                print("Thanks")   
        except ValueError:
                    print("Invalid input. try again")

    
            player2_inputA = int(input("Player 2, please choose a number to target, from 1 - 9... "))
            if 10 >= player2_inputA <= 0:
                print("Number must be between 1 - 9, please try again.")
            else:
                print("Thanks")

            return player1_inputA, player2_inputA
    
def getnumrb():
    while True:
            player1_inputB = int(input("Player 1, please choose a number to hide, from 1 - 9... "))
            if 10 >= player1_inputB <= 0:
                print("Number must be between 1 - 9, please try again.")
            else:
                print("Thanks")   

            player2_inputB = int(input("Player 2, please choose a number to target, from 1 - 9... "))
            if 10 >= player2_inputB <= 0:
                print("Number must be between 1 - 9, please try again.")
            else:
                print("Thanks")

            return player1_inputB, player2_inputB

#The cal_round function must calculate the difference between the 2 values the players chose for each half round.
def cal_round(player1_inputA, player2_inputA, player2_inputB, player1_inputB):
    while True:
        if player1_inputA < player2_inputA:
            p1ra = player2_inputA - player1_inputA
        elif player1_inputA > player2_inputA:
            p1ra = player1_inputA - player2_inputA
        elif player1_inputA == player2_inputA:
            print("Player 1 has become LUNCH!")
            break

        if player2_inputB < player1_inputB:
            p2rb = player1_inputB - player2_inputB
        elif player2_inputB > player1_inputB:
            p2rb = player2_inputB - player1_inputB
        elif player2_inputB == player1_inputB:
            print("Player 2 has become DINNER!")
            break

        return p1ra, p2rb




main_func()


