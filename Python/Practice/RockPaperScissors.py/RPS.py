import random
import tkinter as tk

# RPS vs CPU

# Get players choice and convert it to lower case
def get_player_choice():
    player_choice = input("Please choose: R = Rock, P = Paper and S = Scissors: ").lower()
    if player_choice in ['r', 'p', 's']:
        if player_choice == 'r':
            player_choice = "Rock"
        elif player_choice == 's' :
            player_choice = "Scissors"
        elif player_choice == "p":
            player_choice = "Paper"

        print(f"Player chose: {player_choice}")
        return player_choice
    else:
        print("Invalid player entry! ")
        return None

# generate cpu's choice
def get_cpu_choice():
    cpu_choice = random.choice(["Rock", "Paper", "Scissors"])
    print(f"CPU chose: {cpu_choice}")
    return cpu_choice

# Rock beats scissors, Scissors beats paper, Paper beats Rock
def game_logic(player_choice, cpu_choice):
    if player_choice == cpu_choice:
        print('Draw!')
    elif (player_choice == "Rock" and cpu_choice == "Scissors") or (player_choice == "Scissors" and cpu_choice == "Paper") or (player_choice == "Paper" and cpu_choice == "Rock"):
        print("Player wins")
    else:
        print("CPU wins!")


while True:
    player = get_player_choice()
    if player == "quit":
        print("Thanks For Playing... Bye.")
        break
    elif player:
        cpu = get_cpu_choice()
        game_logic(player, cpu)