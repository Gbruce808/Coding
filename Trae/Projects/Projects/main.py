import tkinter as tk
from tkinter import ttk, messagebox
import os
import json
import sys
from pathlib import Path

# Set base_path to current working directory when frozen, else script folder
if getattr(sys, 'frozen', False):
    base_path = Path(os.getcwd())  # Folder where EXE is run
else:
    base_path = Path(os.path.dirname(os.path.abspath(__file__)))

DATA_FILE = base_path / "imsdata.txt"

class InventoryManager:
    def __init__(self, root):
        self.root = root
        self.root.title("WTBSA IMS IT Equipment")
        self.inventory = []
        self.selected_index = None
        self.sort_column = None
        self.sort_reverse = False
        self.create_widgets()
        self.load_data()
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)  # Save on close

    def create_widgets(self):
        heading = tk.Label(self.root, text="WTBSA IMS IT Equipment", font=("Arial", 16, "bold"))
        heading.grid(row=0, column=0, columnspan=3, pady=10)
        fields = ["Type", "Manufacturer", "Model Number", "Serial Number", "Asset Number", "Description", "Location"]
        self.entries = {}
        for i, field in enumerate(fields):
            label = tk.Label(self.root, text=field)
            label.grid(row=i+1, column=0, sticky=tk.W, padx=5, pady=2)
            entry = tk.Entry(self.root)
            entry.grid(row=i+1, column=1, padx=5, pady=2)
            self.entries[field] = entry
        tk.Label(self.root, text="Color").grid(row=len(fields)+1, column=0, sticky=tk.W, padx=5, pady=2)
        self.color_var = tk.StringVar(value="Blue")
        color_options = ["Blue", "Red", "Black", "Yellow"]
        color_menu = ttk.Combobox(self.root, textvariable=self.color_var, values=color_options, state="readonly")
        color_menu.grid(row=len(fields)+1, column=1, padx=5, pady=2)
        self.in_use_var = tk.BooleanVar()
        in_use_cb = tk.Checkbutton(self.root, text="In Use", variable=self.in_use_var)
        in_use_cb.grid(row=len(fields)+2, column=0, sticky=tk.W, padx=5, pady=2)
        add_btn = tk.Button(self.root, text="Add Item", command=self.add_item)
        add_btn.grid(row=len(fields)+3, column=0, padx=5, pady=5)
        update_btn = tk.Button(self.root, text="Update Item", command=self.update_item)
        update_btn.grid(row=len(fields)+3, column=1, padx=5, pady=5)
        delete_btn = tk.Button(self.root, text="Delete Item", command=self.delete_item)
        delete_btn.grid(row=len(fields)+3, column=2, padx=5, pady=5)
        columns = ("Type", "Manufacturer", "Model Number", "Serial Number", "Asset Number", "Description", "Location", "Color", "In Use")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings", height=10)
        for col in columns:
            self.tree.heading(col, text=col, command=lambda c=col: self.sort_by_column(c))
            self.tree.column(col, width=100)
        self.tree.grid(row=len(fields)+4, column=0, columnspan=3, padx=5, pady=5)
        self.tree.bind('<<TreeviewSelect>>', self.on_select)
        self.style = ttk.Style()
        self.tree.tag_configure("blue", background="#cce6ff")
        self.tree.tag_configure("red", background="#ffd6cc")
        self.tree.tag_configure("black", background="#e6e6e6")
        self.tree.tag_configure("yellow", background="#ffffcc")

    def add_item(self):
        item = {field: self.entries[field].get() for field in self.entries}
        item["Color"] = self.color_var.get()
        item["In Use"] = self.in_use_var.get()
        if not all(item[field] for field in self.entries):
            messagebox.showwarning("Input Error", "Please fill in all fields.")
            return
        self.inventory.append(item)
        self.refresh_table()
        self.clear_entries()
        self.save_data()

    def update_item(self):
        if self.selected_index is None:
            messagebox.showwarning("Selection Error", "No item selected.")
            return
        if not messagebox.askyesno("Confirm Update", "Are you sure you want to update this item?"):
            return
        item = {field: self.entries[field].get() for field in self.entries}
        item["Color"] = self.color_var.get()
        item["In Use"] = self.in_use_var.get()
        self.inventory[self.selected_index] = item
        self.refresh_table()
        self.clear_entries()
        self.save_data()

    def delete_item(self):
        if self.selected_index is None:
            messagebox.showwarning("Selection Error", "No item selected.")
            return
        if not messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this item?"):
            return
        del self.inventory[self.selected_index]
        self.refresh_table()
        self.clear_entries()
        self.save_data()

    def on_select(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        index = self.tree.index(selected[0])
        self.selected_index = index
        item = self.inventory[index]
        for field in self.entries:
            self.entries[field].delete(0, tk.END)
            self.entries[field].insert(0, item[field])
        self.color_var.set(item["Color"])
        self.in_use_var.set(item["In Use"])

    def refresh_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for idx, item in enumerate(self.inventory):
            values = [item[field] for field in self.entries] + [item["Color"], "Yes" if item["In Use"] else "No"]
            tag = item["Color"].lower()
            self.tree.insert("", tk.END, values=values, tags=(tag,))

    def clear_entries(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        self.color_var.set("Blue")
        self.in_use_var.set(False)
        self.selected_index = None

    def sort_by_column(self, col):
        if self.sort_column == col:
            self.sort_reverse = not self.sort_reverse
        else:
            self.sort_column = col
            self.sort_reverse = False
        def sort_key(item):
            val = item.get(col, "")
            try:
                return float(val)
            except ValueError:
                return val.lower()
        self.inventory.sort(key=sort_key, reverse=self.sort_reverse)
        self.refresh_table()

    def save_data(self):
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(self.inventory, f, ensure_ascii=False, indent=2)
        except Exception as e:
            messagebox.showerror("Save Error", f"Failed to save data:\n{e}")

    def load_data(self):
        if DATA_FILE.exists():
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    self.inventory = json.load(f)
            except Exception as e:
                messagebox.showerror("Load Error", f"Failed to load data:\n{e}")
                self.inventory = []
            self.refresh_table()

    def on_closing(self):
        self.save_data()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = InventoryManager(root)
    root.mainloop()
