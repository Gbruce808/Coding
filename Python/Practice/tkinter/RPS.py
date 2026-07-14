# Importing the random module for the CPU's random.choice() method
import random

# importing the tkinter module for the GUI creation
import tkinter as tk

# importing messagebox for user notifications
from tkinter import messagebox

# Defining a class for modular approach 
class GUI:
    # init method for GUI class, this will launch the GUI when an object is created.
    def __init__(self):
        # creating the main window using tkinter
        self.main_window = tk.Tk()

        # creating title for main_window
        self.main_window.title("Rock Paper Scissors")

        # Setting the default geometry for the main_window
        self.main_window.geometry("300x200")

        # Fixing the window size
        self.main_window.resizable(False, False)

        # Calling functions (yet to be created)
        self.create_widgets()
        self.main_window.mainloop()


