from classes import Fish, Hook, Bait, Spot
from spots import spots_list
from hooks import hooks_dict

def main():
    run = True
    while run:
        init_time = 720  
        run = start()  


def start():    
    get_play = input("Would you like to start? (Y) yes or (N) no: ").lower()
    if get_play == "n":
        return False  
    elif get_play == "y":
        menu()
    else:
        print("Invalid selection.")
        return True


def menu():
    playerchoice = input("(S)Change spot: \n(H)Change Hook: \n(B)Change Bait: \nEnter your choice: ").lower()

    if playerchoice == "s":
        choose_spot()
    elif playerchoice == "h":
        choose_hook()


def choose_spot():
    current_spot = spots_list[0]

    while True:
        print("\nAvailable Spots:")
        print(f"(0) - Stay in current spot ({current_spot.spot_name})")
        for i, spot in enumerate(spots_list[1:], start=1):
            print(f"({i}) - {spot.spot_name}")
        try:
            playerchoice_spot = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if playerchoice_spot == 0:
            print(f"You stayed at: {current_spot.spot_name}")
            break
        elif 0 < playerchoice_spot < len(spots_list):
            current_spot = spots_list[playerchoice_spot]
            print(f"Your current spot is now: {current_spot.spot_name}")
            break
        else:
            print("Invalid selection. Try again.")


def choose_hook():
    current_hook = hook_dict["1"]

    while True:
        print("\nAvailable Hooks:")
        print(f"(0) - Stay with current hook ({current_hook.size})")
        for i, hook in enumerate(hook_dict.values(), start=1):
            print(f"({i}) - {hook.size} (Strength: {hook.strength})")
        try:
            playerchoice_hook = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if playerchoice_hook == 0:
            print(f"You stayed with: {current_hook.size}")
            break
        elif 0 < playerchoice_hook <= len(hook_dict):
            current_hook = list(hook_dict.values())[playerchoice_hook - 1]
            print(f"Your current hook is now: {current_hook.size}")
            break
        else:
            print("Invalid selection. Try again.")



main()