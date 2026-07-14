# creating a cariable to host input for commands, its empty as to not interfere with any input

command = str("")

#Setting an initial state for car's motion

started = False

#The game happens in this while loop

while True:

#This variable "command" is a place holder for player's input and is set to store it lowercase
     
    command = input("> ").lower()

#This command checks if the car is in motion or stationsary
    
    if command == "check":
        checkcar = started
        if checkcar == False:
            print("Car is stationary")
        else:
            print("Car is moving") 

#The if statement here checks if the car is started

    if command == "start":

#If the car has already been started the game let's you know

        if started:
            print("The car is already started!")

#If the car was not started the Game informs you that it has been 
            
        else:
            started = True
            print("The car has started... ")

# Else if the car is not started ie Stopped, The game let's you know
    
    elif command == "stop":
        if not started:
            print("Car is already stopped!")
    
#If the car was not at rest the game informs you that it now is

        else:
            started = False    
            print("The car has stopped... ")

#This will give the player the instructions for the game

    elif command == "help":
        print("""
start - to start car
stop - to stop the car
quit - to exit the game
check - car status""")

    elif command == "check":
        print(checkcar)

#This command is set to exit the game and break the loop

    elif command == "quit":
        break       

#If the input is not one of the three options available the game will not understand the input.

    else:
        print("Sorry, invalid input detected")
    