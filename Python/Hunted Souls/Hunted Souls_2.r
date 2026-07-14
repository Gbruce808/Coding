p1r2 = int(input("Hunted soul, Please pick a number (1-9)... "))
    p2r2 = int(input("Hunter, please pick a number (1-9)... "))
    
    player1_score = p1r2
    player2_score = p1r2

    print(abs(p1r2 - p2r2))
    
    p1r3 = int(input("Hunted soul, Please pick a number (1-9)... "))
    p2r3 = int(input("Hunter, please pick a number (1-9)... "))

    player1_score = p1r3
    player2_score = p1r3

    print(abs(p1r3 - p2r3))
    
    p1r4 = int(input("Hunted soul, Please pick a number (1-9)... "))
    p2r4 = int(input("Hunter, please pick a number (1-9)... "))

    player1_score = p1r4
    player2_score = p2r4
    
    print(abs(p1r4 - p2r4))
    
    p1r5 = int(input("Hunted soul, Please pick a number (1-9)... "))
    p2r5 = int(input("Hunter, please pick a number (1-9)... "))
    
    player1_score = p1r5
    player2_score = p2r5
    
    print(abs(p1r5 - p2r5))
    
    break


    
    


#Players will take turns being the hunted or the hunter. 

 

#The hunted will guess a number between 1-9
#The hunter will do the same.
#The further the number is from the hunted's number the more points the hunted scores
#If the hunter guesses the right number the hunted scores nothing
#If the hunter guesses the right number 3 times he automatically wins

round1_score = abs(p1r1 - p2r1)
round2_score = abs(p1r2 - p2r2)
round3_score = abs(p1r3 - p2r3)
round4_score = abs(p1r4 - p2r4)
round5_score = abs(p1r5 - p2r5)

print(round1_score)