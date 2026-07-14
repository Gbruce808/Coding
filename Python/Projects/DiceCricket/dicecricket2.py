import tkinter as tk
import random

class DiceCricketGame:
    def __init__(self, root):
        self.root = root
        self.root.title("DiceCricket Game")
        
        # Initialize game variables
        self.total_innings_score = 0
        self.wickets = 10
        self.current_turn = "batting"
        self.batting_player = "Player 1"
        self.bowling_player = "Player 2"
        self.batting_first = None
        self.bowling_first = None
        self.target = None
        self.turn_count = 1

        # Create and place widgets
        self.info_label = tk.Label(root, text="Welcome to DiceCricket\n\nPress 'Start Game' to toss the coin.")
        self.info_label.pack()

        self.start_button = tk.Button(root, text="Start Game", command=self.start_game)
        self.start_button.pack(pady=10)

        self.bat_button = tk.Button(root, text="Bat", command=lambda: self.choose_action("bat"))
        self.bat_button.pack(side=tk.LEFT, padx=10)

        self.bowl_button = tk.Button(root, text="Bowl", command=lambda: self.choose_action("bowl"))
        self.bowl_button.pack(side=tk.LEFT, padx=10)

        self.roll_button = tk.Button(root, text="Roll Dice", command=self.roll_dice)
        self.roll_button.pack(pady=10)

        self.status_label = tk.Label(root, text="", font=("Helvetica", 12))
        self.status_label.pack()

        self.turn_label = tk.Label(root, text="Turn: 1", font=("Helvetica", 12))
        self.turn_label.pack()

        # Disable buttons initially
        self.bat_button.config(state=tk.DISABLED)
        self.bowl_button.config(state=tk.DISABLED)
        self.roll_button.config(state=tk.DISABLED)

    def start_game(self):
        # Coin Toss
        die_player1 = random.randint(1, 6)
        die_player2 = random.randint(1, 6)
        
        if die_player1 > die_player2:
            self.info_label.config(text="Player 1 wins the toss.")
            self.batting_player = "Player 1"
            self.bowling_player = "Player 2"
        elif die_player2 > die_player1:
            self.info_label.config(text="Player 2 wins the toss.")
            self.batting_player = "Player 2"
            self.bowling_player = "Player 1"
        else:
            self.info_label.config(text="Toss is a tie! Re-tossing...")
            self.start_game()  # Retry the toss

        self.bat_button.config(state=tk.NORMAL)
        self.bowl_button.config(state=tk.NORMAL)

    def choose_action(self, action):
        if self.batting_first is None:
            if action == "bat":
                self.batting_first = self.batting_player
                self.bowling_first = self.bowling_player
            else:
                self.batting_first = self.bowling_player
                self.bowling_first = self.batting_player
            self.info_label.config(text=f"{self.batting_first} will bat first.\n\nRoll the dice for each turn.")
            self.roll_button.config(state=tk.NORMAL)
            self.turn_count = 1
            self.total_innings_score = 0
            self.wickets = 10
            self.current_turn = "batting"
            self.update_status()
        else:
            if self.turn_count > 20:
                self.info_label.config(text=f"End of Innings. {self.batting_first} scored {self.total_innings_score} runs.\nSwitching innings...")
                self.turn_count = 1
                self.total_innings_score = 0
                self.wickets = 10
                if self.current_turn == "batting":
                    self.current_turn = "bowling"
                    self.info_label.config(text=f"{self.bowling_first} will now bowl.\n\nRoll the dice for each turn.")
                else:
                    self.current_turn = "batting"
                    self.info_label.config(text=f"{self.batting_first} will now bat, chasing {self.target} to win.")
                self.roll_button.config(state=tk.NORMAL)
            else:
                if self.current_turn == "batting":
                    self.info_label.config(text=f"{self.bowling_first} will now bowl.\n\nRoll the dice for each turn.")
                    self.current_turn = "bowling"
                elif self.current_turn == "bowling":
                    self.info_label.config(text=f"{self.batting_first} will now bat, chasing {self.total_innings_score + 1} to win.")
                    self.current_turn = "batting"
                    self.target = self.total_innings_score + 1

            self.roll_button.config(state=tk.NORMAL)
            self.update_status()

    def roll_dice(self):
        if self.current_turn == "batting":
            self.bat_turn()
        else:
            self.bowl_turn()
        self.turn_count += 1
        self.update_status()

    def bat_turn(self):
        die_roll = random.randint(1, 6)
        if die_roll in [1, 2, 3, 4, 6]:
            self.total_innings_score += die_roll
        elif die_roll == 5:
            pass  # No runs added

    def bowl_turn(self):
        die_roll = random.randint(1, 6)
        if die_roll in [1, 2, 3]:
            pass  # No wickets taken or runs added
        elif die_roll in [4, 6]:
            self.wickets -= 1
            if self.wickets == 0:
                self.info_label.config(text=f"All out! {self.batting_first} scored {self.total_innings_score} runs.")
                self.roll_button.config(state=tk.DISABLED)
                return
        elif die_roll == 5:
            self.total_innings_score += 5

    def update_status(self):
        self.turn_label.config(text=f"Turn: {self.turn_count}")
        if self.current_turn == "batting":
            self.status_label.config(text=f"{self.batting_player} Score: {self.total_innings_score}/{10 - self.wickets}")
        else:
            self.status_label.config(text=f"{self.bowling_player} Score: {self.total_innings_score}/{10 - self.wickets}")

        # Check if the target has been reached
        if self.target and self.total_innings_score >= self.target:
            self.info_label.config(text=f"{self.batting_player} has reached the target of {self.target} and wins! Final Score: {self.total_innings_score}/{10 - self.wickets}")
            self.roll_button.config(state=tk.DISABLED)

# Create the main window
root = tk.Tk()
game = DiceCricketGame(root)
root.mainloop()
