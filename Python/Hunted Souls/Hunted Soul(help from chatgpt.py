quitgame = False





# The aim of the game is to get the highest score after 10 rounds, 5 per player
while not quitgame:
    # Define the range
    start = 1
    end = 9
    
    # Round 1
    p1r1a = int(input("Player 1 is the Hunted soul, Please pick a number (1-9)... "))
    
    if p1r1a > 9 or p1r1a < 1:
        print("Invalid entry, please enter numbers between and including 1-9")
    else:
        quitgame = True    
    p2r1a = int(input("Player 2 is the Hunter, please pick a number (1-9)... "))
    print("Now swap roles!")
    p2r1b = int(input("Player 2 is the Hunted soul, Please pick a number (1-9)... "))
    p1r1b = int(input("Player 1 is the Hunter, please pick a number (1-9)... "))
    
    # Calculate the cyclical gap for player 1
    if p1r1a < p2r1a:
        player1_score = abs(p2r1a - p1r1a)
    else:
        player1_score = abs(p1r1a - p2r1a)

    # Adjust the score to count the steps backwards
    player1_score = min(player1_score, end - player1_score)

    # Calculate the cyclical gap for player 2
    if p2r1b < p1r1b:
        player2_score = abs(p2r1b - p1r1b)
    else:
        player2_score = abs(p1r1b - p2r1b)

    # Adjust the score to count the steps backwards
    player2_score = min(player2_score, end - player2_score)

    # Display the score
    score_board = f"Player 1: {player1_score} VS Player 2: {player2_score}"
    print(score_board)

# Round 2
    p1r2a = int(input("Player 1 is the Hunted soul, Please pick a number (1-9)... "))
    p2r2a = int(input("Player 2 is the Hunter, please pick a number (1-9)... "))
    print("Now swap roles!")
    p2r2b = int(input("Player 2 is the Hunted soul, Please pick a number (1-9)... "))
    p1r2b = int(input("Player 1 is the Hunter, please pick a number (1-9)... "))
    
    # Calculate the cyclical gap for player 1
    if p1r2a < p2r2a:
        player1_score = abs(p2r2a - p1r2a)
    else:
        player1_score = abs(p1r2a - p2r2a)

    # Adjust the score to count the steps backwards
    player1_score = min(player1_score, end - player1_score)

    # Calculate the cyclical gap for player 2
    if p2r2b < p1r2b:
        player2_score = abs(p2r2b - p1r2b)
    else:
        player2_score = abs(p1r2b - p2r2b)

    # Adjust the score to count the steps backwards
    player2_score = min(player2_score, end - player2_score)

    # Display the score
    score_board = f"Player 1: {player1_score} VS Player 2: {player2_score}"
    print(score_board)


# Round 3
    p1r3a = int(input("Player 1 is the Hunted soul, Please pick a number (1-9)... "))
    p2r3a = int(input("Player 2 is the Hunter, please pick a number (1-9)... "))
    print("Now swap roles!")
    p2r3b = int(input("Player 2 is the Hunted soul, Please pick a number (1-9)... "))
    p1r3b = int(input("Player 1 is the Hunter, please pick a number (1-9)... "))
    
    # Calculate the cyclical gap for player 1
    if p1r3a < p2r3a:
        player1_score = abs(p2r3a - p1r3a)
    else:
        player1_score = abs(p1r3a - p2r3a)

    # Adjust the score to count the steps backwards
    player1_score = min(player1_score, end - player1_score)

    # Calculate the cyclical gap for player 2
    if p2r3b < p1r3b:
        player2_score = abs(p2r3b - p1r3b)
    else:
        player2_score = abs(p1r3b - p2r3b)

    # Adjust the score to count the steps backwards
    player2_score = min(player2_score, end - player2_score)

    # Display the score
    score_board = f"Player 1: {player1_score} VS Player 2: {player2_score}"
    print(score_board)

# Round 4
    p1r4a = int(input("Player 1 is the Hunted soul, Please pick a number (1-9)... "))
    p2r4a = int(input("Player 2 is the Hunter, please pick a number (1-9)... "))
    print("Now swap roles!")
    p2r4b = int(input("Player 2 is the Hunted soul, Please pick a number (1-9)... "))
    p1r4b = int(input("Player 1 is the Hunter, please pick a number (1-9)... "))
    
    # Calculate the cyclical gap for player 1
    if p1r4a < p2r4a:
        player1_score = abs(p2r4a - p1r4a)
    else:
        player1_score = abs(p1r4a - p2r4a)

    # Adjust the score to count the steps backwards
    player1_score = min(player1_score, end - player1_score)

    # Calculate the cyclical gap for player 2
    if p2r4b < p1r4b:
        player2_score = abs(p2r4b - p1r4b)
    else:
        player2_score = abs(p1r4b - p2r4b)

    # Adjust the score to count the steps backwards
    player2_score = min(player2_score, end - player2_score)

    # Display the score
    score_board = f"Player 1: {player1_score} VS Player 2: {player2_score}"
    print(score_board)

# Round 5
    p1r5a = int(input("Player 1 is the Hunted soul, Please pick a number (1-9)... "))
    p2r5a = int(input("Player 2 is the Hunter, please pick a number (1-9)... "))
    print("Now swap roles!")
    p2r5b = int(input("Player 2 is the Hunted soul, Please pick a number (1-9)... "))
    p1r5b = int(input("Player 1 is the Hunter, please pick a number (1-9)... "))
    
    # Calculate the cyclical gap for player 1
    if p1r5a < p2r5a:
        player1_score = abs(p2r5a - p1r5a)
    else:
        player1_score = abs(p1r5a - p2r5a)

    # Adjust the score to count the steps backwards
    player1_score = min(player1_score, end - player1_score)

    # Calculate the cyclical gap for player 2
    if p2r5b < p1r5b:
        player2_score = abs(p2r5b - p1r5b)
    else:
        player2_score = abs(p1r5b - p2r5b)

    # Adjust the score to count the steps backwards
    player2_score = min(player2_score, end - player2_score)

    # Display the score
    score_board = f"Player 1: {player1_score} VS Player 2: {player2_score}"
    print(score_board)
    
    break
