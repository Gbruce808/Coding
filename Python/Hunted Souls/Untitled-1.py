
def calc_round_score():
    pass

# This function handles the number selection process in each turn


      
      
      
      
      
        print("Welcome to HUNDTED SOULS ver1.0")
        

        if start_init == "n":
            quit_game = True
            print("Are you sure you want to quit?")
        elif start_init == "y":
            start_game()
        else:
            print("Please use Y(yes) or N(no) as your answer!")  


def cal_round(player1_inputA, player2_inputA, player2_inputB, player1_inputB):
    while True:
        if  player1_inputA < player2_inputA:
            p1ra = player2_inputA - player1_inputA
        elif player1_inputA > player2_inputA:
            p1ra = player1_inputA - player2_inputA
        elif player2_inputA == player1_inputA:
            print("Player1 has become LUNCH!")
        else:
            break

        if player2_inputB < player1_inputB:
            p2rb = player1_inputB - player2_inputB
        elif player2_inputB > player1_inputB:
            p2rb = player2_inputB - player1_inputB
        elif player2_inputB == player1_inputB:
            print("Player2 became DINNER!")
        else:
            break
        return p1ra, p2rb            
    

    def getnum():
    player1_inputA = int(input("Player 1, please choose a number to hide, from 1 - 9... "))
    player2_inputA = int(input("Player 2, please choose a number to target, from 1 - 9... "))
    print("Roles reversed")
    player2_inputB = int(input("Player 2, please choose a number to hide, from 1 - 9... "))
    player1_inputB = int(input("Player 1, please choose a number to target, from 1 - 9... ")) 

    return player1_inputA, player2_inputA, player2_inputB, player1_inputB