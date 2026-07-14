import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkinter import simpledialog
from tkinter import font as tkfont
import sqlite3

# ==============================================================================
# CORE DATA LOGIC LAYER (SQLITE DATABASE INTEGRATION)
# ==============================================================================
DB_NAME = "todoodle.db"

def init_db():
    """Creates the tasks table if it does not already exist."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            status TEXT NOT NULL DEFAULT 'Active',
            description TEXT DEFAULT ''
        )
    ''')
    conn.commit()
    conn.close()

def save_new_task_to_db(task_name):
    """Inserts a new task row into the database."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO tasks (name, status, description) VALUES (?, ?, ?)",
            (task_name, "Active", f"Description details for {task_name}...")
        )
        conn.commit()
        success = True
    except sqlite3.IntegrityError:
        # Fails safely if unique constraint on 'name' is violated
        success = False
    finally:
        conn.close()
    return success

def update_task_description_in_db(task_name, description_text):
    """Updates only the description column for a given task."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE tasks SET description = ? WHERE name = ?",
        (description_text, task_name)
    )
    conn.commit()
    conn.close()

def update_task_status_in_db(task_name, new_status):
    """Updates only the status column for a given task."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE tasks SET status = ? WHERE name = ?",
        (new_status, task_name)
    )
    conn.commit()
    conn.close()

def delete_tasks_from_db(task_names):
    """Deletes one or multiple tasks using a bulk batch query."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    # Dynamically generates placeholders like (?, ?, ?) based on selection length
    placeholders = ",".join("?" for _ in task_names)
    cursor.execute(f"DELETE FROM tasks WHERE name IN ({placeholders})", task_names)
    conn.commit()
    conn.close()

def get_all_tasks_from_db():
    """Fetches all tasks sorted with Active first, then Complete."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    # Sorting ensures 'Active' comes before 'Complete' alphabetically
    cursor.execute("SELECT name, status FROM tasks ORDER BY status ASC, name ASC")
    rows = cursor.fetchall()
    conn.close()
    return [{"name": row[0], "status": row[1]} for row in rows]

def get_task_details_from_db(task_name):
    """Fetches the complete status and description string for a single task."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT status, description FROM tasks WHERE name = ?", (task_name,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return row[0], row[1]
    return "Active", ""

# ==============================================================================
# UI EVENT HANDLERS
# ==============================================================================
def handle_create_task():
    """Triggered when the 'Create Task' button is clicked."""
    task_name = simpledialog.askstring("Create New Task", "Enter task name:")
    
    if task_name is not None:
        task_name = task_name.strip()
        
        if not task_name:
            messagebox.showwarning("Empty Task", "Task name cannot be empty.")
            return

        # Attempt database insert
        if save_new_task_to_db(task_name):
            update_treeview_display()
            reselect_by_name(task_name)
        else:
            messagebox.showwarning("Duplicate Task", "This task already exists.")

def handle_delete_task():
    """Deletes all currently highlighted items in the list simultaneously."""
    selected_items = task_treeview.selection()
    
    if not selected_items:
        messagebox.showwarning("Selection Missing", "Please click/highlight tasks from the list to delete (Hold Ctrl to select multiple).")
        return

    if len(selected_items) > 1:
        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete these {len(selected_items)} tasks?")
        if not confirm:
            return

    # Gather names of all selected tasks
    task_names_to_delete = [task_treeview.item(item, "values")[0] for item in selected_items]
    
    # Batch delete from SQLite
    delete_tasks_from_db(task_names_to_delete)

    update_treeview_display()
    
    # Reset detail views
    task_name_label.config(text=" Task Name")
    description_box.delete("1.0", tk.END)

def handle_save_description():
    """Saves the current text box contents to the database."""
    try:
        selected_item = task_treeview.selection()[0]
        task_name = task_treeview.item(selected_item, "values")[0]
        
        updated_text = description_box.get("1.0", "end-1c")
        update_task_description_in_db(task_name, updated_text)
        
        messagebox.showinfo("Saved", f"Changes to '{task_name}' saved!")
        
    except IndexError:
        messagebox.showwarning("Save Failed", "Please select a task from the list before saving.")

def handle_toggle_status():
    """Alternates task status between Active and Complete within the database."""
    try:
        selected_item = task_treeview.selection()[0]
        task_name = task_treeview.item(selected_item, "values")[0]
        
        current_status, _ = get_task_details_from_db(task_name)
        new_status = "Complete" if current_status == "Active" else "Active"
        
        update_task_status_in_db(task_name, new_status)
                
        # Refresh the sidebar display and re-highlight the item
        update_treeview_display()
        reselect_by_name(task_name)
        
    except IndexError:
        messagebox.showwarning("Toggle Failed", "Please select a task from the list to toggle its status.")

def on_task_single_click(event):
    """Clicking once on a task immediately pulls its context into the panel."""
    try:
        root.after(50, load_selected_task_details)
    except IndexError:
        pass

def load_selected_task_details():
    """Helper to load database row content into the right panel."""
    try:
        selected_item = task_treeview.selection()[0]
        task_name = task_treeview.item(selected_item, "values")[0]
        
        task_name_label.config(text=f" {task_name}")
        description_box.delete("1.0", tk.END)
        
        _, description_text = get_task_details_from_db(task_name)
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
    """Pulls organized tasks from the database and updates UI elements."""
    for item in task_treeview.get_children():
        task_treeview.delete(item)
        
    # Sorted data directly from SQL query engine
    tasks = get_all_tasks_from_db()
    
    for task in tasks:
        status_indicator = " [Done]" if task['status'] == "Complete" else ""
        item_id = task_treeview.insert("", tk.END, values=(task['name'], status_indicator))
        
        if task['status'] == "Complete":
            task_treeview.item(item_id, tags=("strike",))

# ==============================================================================
# WINDOW SETUP & UI LAYOUT BLUEPRINT
# ==============================================================================
# Initialize database schema before building the UI window
init_db()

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
task_treeview.heading("Status", text="")

task_treeview.column("Name", width=160, anchor="w")
task_treeview.column("Status", width=50, minwidth=50, stretch=tk.FALSE, anchor="center")
task_treeview.pack(fill="both", expand=True, padx=10, pady=(0, 10))

task_treeview.tag_configure("strike", font=strike_font, foreground="gray")

# Linked to single click event handler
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

toggle_btn = ttk.Button(action_bar_frame, text="Toggle Status", command=handle_toggle_status)
toggle_btn.pack(side="left", padx=5)

save_btn = ttk.Button(action_bar_frame, text="Save", command=handle_save_description)
save_btn.pack(side="left", padx=5)

# Load initial datasets out of SQLite storage
update_treeview_display()

root.mainloop()