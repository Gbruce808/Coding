import tkinter as tk
from tkinter import messagebox

class GuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Number Guessing Game")

        self.round = 1
        self.scores = {1: 0, 2: 0}
        self.current_player = 1
        self.player_choices = {1: None, 2: None}
        self.game_over = False

        # Setup UI elements
        self.label = tk.Label(root, text="Player 1, choose a number between 1 and 9")
        self.label.pack()

        # Entry box with masking (like a password field)
        self.entry = tk.Entry(root, show="*")
        self.entry.pack()

        self.button = tk.Button(root, text="Submit", command=self.submit_choice)
        self.button.pack()

        self.score_label = tk.Label(root, text="Scores - Player 1: 0, Player 2: 0")
        self.score_label.pack()

    def submit_choice(self):
        try:
            choice = int(self.entry.get())
            if not (1 <= choice <= 9):
                messagebox.showerror("Invalid Input", "Please choose a number between 1 and 9.")
                return
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter an integer.")
            return

        self.entry.delete(0, tk.END)

        if self.player_choices[self.current_player] is None:
            self.player_choices[self.current_player] = choice
            self.switch_player()
        else:
            self.check_guess(choice)

    def switch_player(self):
        if self.current_player == 1:
            self.label.config(text="Player 2, guess the number")
            self.current_player = 2
        else:
            self.check_score()
            if not self.game_over:
                self.next_round()

    def check_guess(self, guess):
        opponent = 1 if self.current_player == 2 else 2
        if guess == self.player_choices[opponent]:
            messagebox.showinfo("Game Over", f"Player {self.current_player} guessed correctly! Player {self.current_player} wins!")
            self.game_over = True
            self.root.quit()
        else:
            score_difference = abs(guess - self.player_choices[opponent])
            self.scores[opponent] += score_difference
            self.player_choices[self.current_player] = None
            self.switch_player()

    def check_score(self):
        self.score_label.config(text=f"Scores - Player 1: {self.scores[1]}, Player 2: {self.scores[2]}")

    def next_round(self):
        self.round += 1
        if self.round > 5:
            self.end_game()
        else:
            self.label.config(text=f"Player 1, choose a number between 1 and 9 (Round {self.round})")
            self.current_player = 1

    def end_game(self):
        if self.scores[1] > self.scores[2]:
            winner = 1
        elif self.scores[2] > self.scores[1]:
            winner = 2
        else:
            winner = None

        if winner:
            messagebox.showinfo("Game Over", f"Player {winner} wins based on total score!")
        else:
            messagebox.showinfo("Game Over", "The game is a draw!")
        self.root.quit()

if __name__ == "__main__":
    root = tk.Tk()
game = GuessingGame(root)
root.mainloop()

### Key Changes:
#- **Masked Input:** The `tk.Entry` widget now uses the `show="*"` option, which masks the input like a password field. This ensures that the number entered by a player is not visible to the other player.

### How It Works:
#- When a player enters their number, the input will be displayed as asterisks (`*`), so only the player entering the number can see what they are typing.
#- The rest of the game logic remains the same.

### Running the Game:
#1. Copy the code into a Python file (e.g., `guessing_game_gui.py`).
#2. Run the file in your Python environment.

#This modification ensures that the players' choices are kept private, making the game fairer and more competitive. Let me know if you need any further adjustments!
