#This will be a 2 player game


quitgame = False

#The aim of tjhe game is to get the highest score after 10 rounds, 5 per player

while quitgame == False:
    start = 1
    end = 9
#ROUND 1
    p1r1a = int(input("player 1 is the Hunted soul, Please pick a number (1-9)... "))
    p2r1a = int(input("player 2 is the Hunter, please pick a number (1-9)... "))
    print("now swap roles!")
    p2r1b = int(input("player 2 is the Hunted soul, Please pick a number (1-9)... "))
    p1r1b = int(input("player 1 is the Hunter, please pick a number (1-9)... "))
    
    player1_score = (abs(p1r1a - p2r1a))
    player2_score = (abs(p1r1b - p2r1b))


    score_board = (f"Player1 ", player1_score),  "VS",  (f"Player2 ", player2_score)
    print(score_board) 
    
    break