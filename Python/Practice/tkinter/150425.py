import tkinter as tk

root = tk.Tk()                                      #   Initializes the GUI and creates the window
root.title("Tkinter Practice")                      #   Creates a title for the title bar of the window
root.geometry("400x300")                            #   This sets the dimensions of the window ("width"x"height")
label = tk.Label(root, text="New window")           #   Basically the python equivalent of <h1> in HTML... its a label
label.pack()                                        #   .pack() places widgets in the window

root.mainloop()                                     #   Calls the root function and starts the program loop