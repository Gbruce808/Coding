import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("ToDoodle")
root.geometry("800x500")  # Sets the wide aspect ratio of your wireframe

# --- Configure Window Grid Structure ---
# This ensures that your layout scales correctly when resizing the window
root.columnconfigure(0, weight=1)  # Left Column (Sidebar) gets a smaller width share
root.columnconfigure(1, weight=3)  # Right Column (Content Area) gets a much larger width share
root.rowconfigure(1, weight=1)     # Rows 1 allows the main panels to stretch all the way down

# ==============================================================================
# 1. TOP BANNER SECTION
# ==============================================================================
# columnspan=2 makes this section stretch across both left and right panel columns
title_frame = ttk.Frame(root)
title_frame.grid(row=0, column=0, columnspan=2, pady=15, sticky="ew")

title_label = ttk.Label(title_frame, text=" ToDoodle ", font=("Arial", 16, "bold"), borderwidth=1, relief="solid", padding=8)
title_label.pack()


# ==============================================================================
# 2. LEFT SIDEBAR SECTION (Tasks List)
# ==============================================================================
sidebar_frame = ttk.Frame(root, borderwidth=1, relief="solid")
sidebar_frame.grid(row=1, column=0, padx=(15, 5), pady=15, sticky="nsew")

# Nested sub-frame to keep the "Create" and "Delete" buttons horizontally aligned
btn_frame = ttk.Frame(sidebar_frame)
btn_frame.pack(fill="x", padx=10, pady=10)

create_btn = ttk.Button(btn_frame, text="Create New")
create_btn.pack(side="left", padx=2, expand=True, fill="x")

delete_btn = ttk.Button(btn_frame, text="Delete Task")
delete_btn.pack(side="left", padx=2, expand=True, fill="x")

# Listbox widget to show select-driven records (1, 2, 3, 4)
task_listbox = tk.Listbox(sidebar_frame, font=("Arial", 11), selectmode=tk.SINGLE)
task_listbox.pack(fill="both", expand=True, padx=10, pady=(0, 10))

# Visual placeholders to match your sketch
task_listbox.insert(tk.END, "1. Task 1")
task_listbox.insert(tk.END, "2. Task 2")
task_listbox.insert(tk.END, "3. Task 3")
task_listbox.insert(tk.END, "4. Task 4")


# ==============================================================================
# 3. RIGHT PANEL SECTION (Task Details)
# ==============================================================================
content_frame = ttk.Frame(root, borderwidth=1, relief="solid")
content_frame.grid(row=1, column=1, padx=(5, 15), pady=15, sticky="nsew")

# Task Header Text
task_name_label = ttk.Label(content_frame, text="Name of Task", font=("Arial", 13, "bold"))
task_name_label.pack(anchor="w", padx=15, pady=(15, 5))

# Multi-line Editable Text Block for Details
# Restrained heights/widths keep it inside the standard view, letting Save sit perfectly below
description_box = tk.Text(content_frame, font=("Arial", 11), wrap="word", height=10, width=40)
description_box.pack(fill="both", expand=True, padx=15, pady=5)

# Visual content placeholders to match your sketch
description_box.insert("1.0", "Description of task (Text box)\nEditable")

# Save Button pinned to the bottom right corner of the right panel
save_btn = ttk.Button(content_frame, text="Save")
save_btn.pack(anchor="e", padx=15, pady=15)


# Start the main layout view loop
root.mainloop()