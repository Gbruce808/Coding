Check numbers 

def num_check1A(player1_inputA):
        if player1_inputA <= 0:
            print("Number must be between 1 - 9, please try again.")
        elif player1_inputA >= 9:
            print("Number must be between 1 - 9, please try again.")

def num_check1B(player1_inputB):
    while not player1_inputB == type(int):
        print("invalid choice!!! try again...")
        if player1_inputB <= 0:
            print("Number must be between 1 - 9, please try again.")
        elif player1_inputB >= 9:
            print("Number must be between 1 - 9, please try again.")

def num_check2A(player2_inputA):
    while not player2_inputA == type(int):
        print("invalid choice!!! try again...")
        if player2_inputA <= 0:
            print("Number must be between 1 - 9, please try again.")
        elif player2_inputA >= 9:
            print("Number must be between 1 - 9, please try again.")

def num_check2B(player2_inputB):
    while not player2_inputB == type(int):
        print("invalid choice!!! try again...")
        if player2_inputB <= 0:
            print("Number must be between 1 - 9, please try again.")
        elif player2_inputB >= 9:
            print("Number must be between 1 - 9, please try again.")
