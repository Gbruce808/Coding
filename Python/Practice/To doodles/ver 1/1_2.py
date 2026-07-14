import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkinter import simpledialog
from tkinter import font as tkfont
import os

# ==============================================================================
# CORE DATA LOGIC LAYER
# ==============================================================================
task_list = []

def save_task_to_file(task_name, status, description_text):
    """Writes both status and description to the text file."""
    filename = f"{task_name}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"STATUS: {status}\n")
        f.write("---\n")
        f.write(description_text)

def read_task_from_file(task_name):
    """Reads status and description from a text file."""
    filename = f"{task_name}.txt"
    status = "Active"
    description = ""
    
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            lines = f.readlines()
            
        if lines and lines[0].startswith("STATUS:"):
            status = lines[0].replace("STATUS:", "").strip()
            
        try:
            separator_index = lines.index("---\n")
            description = "".join(lines[separator_index + 1:])
        except ValueError:
            description = "".join(lines)
            
    return status, description

def handle_create_task():
    """Triggered when the 'Create Task' button is clicked."""
    task_name = simpledialog.askstring("Create New Task", "Enter task name:")
    
    if task_name is not None:
        task_name = task_name.strip()
        
        if not task_name:
            messagebox.showwarning("Empty Task", "Task name cannot be empty.")
            return

        if any(task['name'] == task_name for task in task_list):
            messagebox.showwarning("Duplicate Task", "This task already exists.")
        else:    
            task_list.append({"name": task_name, "status": "Active"})
            save_task_to_file(task_name, "Active", f"Description details for {task_name}...")
            update_treeview_display()

def handle_delete_task():
    """FIX: Deletes all currently highlighted items in the list simultaneously (Bulk Deletion)."""
    selected_items = task_treeview.selection()
    
    if not selected_items:
        messagebox.showwarning("Selection Missing", "Please click/highlight tasks from the list to delete (Hold Ctrl to select multiple).")
        return

    # Confirm bulk deletion if multiple items are selected
    if len(selected_items) > 1:
        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete these {len(selected_items)} tasks?")
        if not confirm:
            return

    for item in selected_items:
        task_name = task_treeview.item(item, "values")[0]
        
        filename = f"{task_name}.txt"
        if os.path.exists(filename):
            os.remove(filename)
        
        global task_list
        task_list = [task for task in task_list if task['name'] != task_name]

    update_treeview_display()
    
    # Reset detail views
    task_name_label.config(text=" Task Name")
    description_box.delete("1.0", tk.END)

def handle_save_description():
    """Saves the current text box contents while preserving the task's active/complete status."""
    try:
        selected_item = task_treeview.selection()[0]
        task_name = task_treeview.item(selected_item, "values")[0]
        
        current_status = "Active"
        for task in task_list:
            if task['name'] == task_name:
                current_status = task['status']
                break
                
        updated_text = description_box.get("1.0", "end-1c")
        save_task_to_file(task_name, current_status, updated_text)
        messagebox.showinfo("Saved", f"Changes to '{task_name}' saved!")
        
    except IndexError:
        messagebox.showwarning("Save Failed", "Please select a task from the list before saving.")

def handle_toggle_status():
    """NEW: Linked to the Toggle button. Alternates task status and updates files."""
    try:
        selected_item = task_treeview.selection()[0]
        task_name = task_treeview.item(selected_item, "values")[0]
        
        new_status = "Active"
        for task in task_list:
            if task['name'] == task_name:
                task['status'] = "Complete" if task['status'] == "Active" else "Active"
                new_status = task['status']
                
                # Update file status header without altering written notes
                _, current_description = read_task_from_file(task_name)
                save_task_to_file(task_name, new_status, current_description)
                break
                
        # Refresh the sidebar display and re-highlight the item
        update_treeview_display()
        reselect_by_name(task_name)
        
    except IndexError:
        messagebox.showwarning("Toggle Failed", "Please select a task from the list to toggle its status.")

def on_task_single_click(event):
    """FIXED: Clicking once on a task immediately pulls its context into the panel."""
    try:
        # Give Tkinter a brief millisecond to register the click highlight before reading selection
        root.after(50, load_selected_task_details)
    except IndexError:
        pass

def load_selected_task_details():
    """Helper to load disk content into the right panel."""
    try:
        selected_item = task_treeview.selection()[0]
        task_name = task_treeview.item(selected_item, "values")[0]
        
        task_name_label.config(text=f" {task_name}")
        description_box.delete("1.0", tk.END)
        
        _, description_text = read_task_from_file(task_name)
        description_box.insert("1.0", description_text)
    except IndexError:
        pass

def reselect_by_name(name):
    """Helper to keep an active item highlighted across layout refreshes."""
    for item in task_treeview.get_children():
        if task_treeview.item(item, "values")[0] == name:
            task_treeview.selection_set(item)
            task_treeview.focus(item)
            break

def update_treeview_display():
    """Sorts data, updates tags, and pushes structured task list items to the screen."""
    for item in task_treeview.get_children():
        task_treeview.delete(item)
        
    # Sort: Put Active items first, Complete items last
    sorted_tasks = sorted(task_list, key=lambda k: k['status'])
    
    for task in sorted_tasks:
        status_indicator = " [Done]" if task['status'] == "Complete" else ""
        item_id = task_treeview.insert("", tk.END, values=(task['name'], status_indicator))
        
        if task['status'] == "Complete":
            task_treeview.item(item_id, tags=("strike",))

def load_saved_tasks_on_startup():
    """Scans local folder on load to recover previous sessions."""
    for file in os.listdir("."):
        if file.endswith(".txt"):
            task_name = file.replace(".txt", "")
            status, _ = read_task_from_file(task_name)
            task_list.append({"name": task_name, "status": status})
    update_treeview_display()

# ==============================================================================
# WINDOW SETUP & UI LAYOUT BLUEPRINT
# ==============================================================================
root = tk.Tk()
root.title("ToDoodle")
root.geometry("850x650")

default_font = tkfont.nametofont("TkDefaultFont")
strike_font = default_font.copy()
strike_font.config(overstrike=True)

root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=3)
root.rowconfigure(1, weight=1)

# Banner setup
title_frame = ttk.Frame(root)
title_frame.grid(row=0, column=0, columnspan=2, pady=15, sticky="ew")
title_label = ttk.Label(title_frame, text="ToDoodle", font=("Arial", 20, "bold"))
title_label.pack()

# Left Sidebar
sidebar_frame = ttk.Frame(root, borderwidth=1, relief="solid")
sidebar_frame.grid(row=1, column=0, padx=(15, 5), pady=15, sticky="nsew")

btn_frame = ttk.Frame(sidebar_frame)
btn_frame.pack(fill="x", padx=10, pady=10)

create_btn = ttk.Button(btn_frame, text="Create Task", command=handle_create_task)
create_btn.pack(side="left", padx=2, expand=True, fill="x")

delete_btn = ttk.Button(btn_frame, text="Delete Task", command=handle_delete_task)
delete_btn.pack(side="left", padx=2, expand=True, fill="x")

# --- Upgraded Grid: Single Column View with Extended Bulk Select Allowed ---
task_treeview = ttk.Treeview(sidebar_frame, columns=("Name", "Status"), show="headings", selectmode="extended")
task_treeview.heading("Name", text="Your Active Tasks")
task_treeview.heading("Status", text="") # Hidden status label text column

task_treeview.column("Name", width=160, anchor="w")
task_treeview.column("Status", width=50, minwidth=50, stretch=tk.FALSE, anchor="center")
task_treeview.pack(fill="both", expand=True, padx=10, pady=(0, 10))

task_treeview.tag_configure("strike", font=strike_font, foreground="gray")

# FIXED: Linked to single click event handler
task_treeview.bind("<<TreeviewSelect>>", on_task_single_click)

# Content Frame
content_frame = ttk.Frame(root, borderwidth=1, relief="solid")
content_frame.grid(row=1, column=1, padx=(5, 15), pady=15, sticky="nsew")

task_name_label = ttk.Label(content_frame, text=" Task Name", font=("Arial", 13, "bold"))
task_name_label.pack(anchor="w", padx=15, pady=(15, 5))

description_box = tk.Text(content_frame, font=("Arial", 11), wrap="word", height=10, width=40)
description_box.pack(fill="both", expand=True, padx=15, pady=5)

# --- Bottom Action Controls Subframe ---
action_bar_frame = ttk.Frame(content_frame)
action_bar_frame.pack(anchor="e", padx=15, pady=15)

# NEW: Toggle Status button pinned next to the save button
toggle_btn = ttk.Button(action_bar_frame, text="Toggle Status", command=handle_toggle_status)
toggle_btn.pack(side="left", padx=5)

save_btn = ttk.Button(action_bar_frame, text="Save", command=handle_save_description)
save_btn.pack(side="left", padx=5)

load_saved_tasks_on_startup()

root.mainloop()