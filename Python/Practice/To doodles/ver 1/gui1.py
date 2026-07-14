import tkinter as tk
from tkinter import ttk


# Window Setup
"""
tk.TK() is basically saying tkinter.Tk() meaing that its using the Tk method 
inside tkinter 
Tk.() baiscally initializes the Tkinter window setup
 so root becomes the setup init for the created window

root.title("Todoodle")
This is saying... root is now a window. lets title the window this("ToDoodle")
title() is a method in the tkinter library which allows you to title the window

root.geometry("800x650")
This is setting dimensions to the window size, i chose the size of the window 
to be 800 x 650 for now
as the design continues we will ensure the size is scalable
"""
root = tk.Tk()
root.title("ToDoodle")
root.geometry("800x650")


# UI layout
# Setting up the grid structure 
"""
root.columnconfigure(0, weight = 1) 
columnconfigure() is a method like title or geomtry, it takes the parameters 
for the column index and assinging a weight to it in terms of importance = 1 
the importance referes to the amount of space shared in resizing the window. 
The higher the importance the more share space they are allocated

root.columnconfigure(1, weight = 3)
This is saying that the second column carries more importance than the first
Thus, when the window is resize, the second column gets more share space 
on the window

root.rowconfigure(1, weight = 1)
this is saying that the second row on the grid will have 100% of any vertical 
expansion
"""
root.columnconfigure(0, weight = 1)
root.columnconfigure(1, weight = 3)
root.rowconfigure(1, weight = 1)


# Banner setup
"""
title_frame = ttk.Frame(root)
Here we create a frame to display the title of a program using the ttk.Frame() method
we pass root as a parameter to assign the frame to the root window.

title_frame.grid(row = 0, column = 0, columnspan = 2, pady = 15, stick="ew")
We are now saying, take this title frame we put it in the root window using the grid method
it should be put on row 0, column 0 of the root's grid and allow the column to span by 2, pad it by 15 pixels
(top and bottom, which adds up to 30 pixels) and have it expand outward only to the 
east and west 
"""
title_frame = ttk.Frame(root)
title_frame.grid(row = 0, column = 0, columnspan = 2, pady = 15, sticky="ew")

"""
title_label = ttk.Label(title_frame, text = "ToDoodle", font=("Arial", 20, "bold"))
Now we create a label using the Label() method and assign it to a variable we named title_label.
inside the Label() method we saying, assign this label to title_frame meaning it is now subject to the frame we 
created above. We use the text parameter to type the wording of the title as well as font, size and styling

title_label.pack()
We have created the dimensions for the "container" we will put the label in and thus we just "pack" it into the frame
that was specified in the creation of the label ie. title_frame

"""
title_label = ttk.Label(title_frame, text = "ToDoodle", font=("Arial", 20, "bold"))
title_label.pack()


# Left Sidebar
"""
sidebar_frame = ttk.Frame(root, borderwidth = 1, relief = "solid")
sidebar_frame.grid(row = 1, column = 0, padx = (15, 5), pady = 15, sticky = "nsew")
Here we creating the frame for the side bar which will list the existing tasks and the buttons used to create or delete them.  
A frame is a widget, and like all widgets, the first parameter we enter is to what external frame it belongs to. in this case root
as we have the title set in root on row 0 and column 0 which spans to column 1 this side bar will be placed in row 1 column 0 of root
we assigning it a borderwidth of 1 and relief as solid to keep thing basic. 
We are also allowing for padding 15 on all sides but on x-axis i have it set to only pad = 5 to allow the widget in row 1 column 1 to 
look inline
"""
sidebar_frame = ttk.Frame(root, borderwidth = 1, relief = "solid")
sidebar_frame.grid(row = 1, column = 0, padx = (15, 5), pady = 15, sticky = "nsew")


# Create New and Delete buttons inside Left Sidebar
"""
btn_frame = ttk.Frame(sidebar_frame)
This means im creating a button frame to place inside the sidebar frame

btn_frame.pack(fill="x", padx = 10, pady = 10)
This means that im packing the button frame i just created into the sidebar frame and filling out the x-axis so that there the child frame
fits neatly into the dimensions of the parent frame "sidebar_frame" and padding it 10px on the x and y - axis.
"""
btn_frame = ttk.Frame(sidebar_frame)
btn_frame.pack(fill="x", padx = 10, pady = 10)

create_btn = ttk.Button(btn_frame, text = "Create Task")
create_btn.pack(side = "left", padx = 2, expand = True, fill = "x")

delete_btn = ttk.Button(btn_frame, text = "Delete Task")
delete_btn.pack(side = "left", padx = 2, expand = True, fill = "x")

task_listbox = tk.Listbox(sidebar_frame, font = ("Ariel", 11), selectmode = tk.SINGLE)
task_listbox.pack(fill = "both", expand = True, padx = 10, pady = (0, 10))


# Content Frame and detail display 
content_frame = ttk.Frame(root, borderwidth = 1, relief = "solid")
content_frame.grid(row = 1, column = 1, padx = (5, 15), pady = 15, sticky = "nsew")

# Content section - Task Header
task_name_label = ttk.Label(content_frame, text = " Task Name", font = ("Arial", 13, "bold"))
task_name_label.pack(anchor = "w", padx = 15, pady = (15, 5))

#Multi-line Editable Text Block 
# Restrained dmensions to keep it inside the standard view, save sits perfectly below
description_box = tk.Text(content_frame, font = ("Arial", 11),wrap = "word", height = 10, width = 40)
description_box.pack(fill = "both", expand = True, padx = 15, pady = 5)





# Save button
save_btn = ttk.Button(content_frame, text = "Save")
save_btn.pack(anchor = "e", padx = 15, pady = 15)





# mainloop init
"""
What root.mainloop() does is run the window, basically executing everything currently set to root so 
window setup and title name and all other widget get run and displayed using this method
"""
root.mainloop()