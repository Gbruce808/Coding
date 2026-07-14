import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

class ITInventoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Company IT Inventory Management")
        self.root.geometry("1200x650")
        
        # Configure a clean, light grey background color for the application
        self.root.configure(bg="#f3f4f6")
        
        # Initialize Database
        self.init_db()
        
        # --- UI LAYOUT ---
        
        # Left Panel: Data Entry Form
        form_canvas = tk.Canvas(self.root, bg="#ffffff", bd=0, highlightthickness=0, width=320)
        form_scrollbar = tk.Scrollbar(self.root, orient="vertical", command=form_canvas.yview)
        
        # FIXED: Changed padding=15 to padx=15, pady=15
        form_frame = tk.Frame(form_canvas, bg="#ffffff", padx=15, pady=15)
        
        form_frame.bind(
            "<Configure>",
            lambda e: form_canvas.configure(scrollregion=form_canvas.bbox("all"))
        )
        form_canvas.create_window((0, 0), window=form_frame, anchor="nw")
        form_canvas.configure(yscrollcommand=form_scrollbar.set)
        
        # Packing the scrollable form mechanism onto the left edge
        form_canvas.pack(side=tk.LEFT, fill=tk.Y, expand=False)
        form_scrollbar.pack(side=tk.LEFT, fill=tk.Y)
        
        tk.Label(form_frame, text="Log New Asset", font=("Arial", 14, "bold"), fg="#1a56db", bg="#ffffff").pack(anchor="w", pady=(0, 15))
        
        # 14 Input Widgets matching your spreadsheet columns
        tk.Label(form_frame, text="Asset Number:", bg="#ffffff").pack(anchor="w", pady=2)
        self.ent_asset_num = tk.Entry(form_frame, width=30)
        self.ent_asset_num.pack(anchor="w", pady=(0, 10))
        
        tk.Label(form_frame, text="Category:", bg="#ffffff").pack(anchor="w", pady=2)
        self.combo_category = ttk.Combobox(form_frame, width=27, values=["Hardware", "Software", "Network", "Peripherals"])
        self.combo_category.current(0)
        self.combo_category.pack(anchor="w", pady=(0, 10))
        
        tk.Label(form_frame, text="Asset Type:", bg="#ffffff").pack(anchor="w", pady=2)
        self.combo_type = ttk.Combobox(form_frame, width=27, values=["Laptop", "Desktop", "Monitor", "Printer", "Switch", "Router", "Server"])
        self.combo_type.current(0)
        self.combo_type.pack(anchor="w", pady=(0, 10))
        
        tk.Label(form_frame, text="Brand:", bg="#ffffff").pack(anchor="w", pady=2)
        self.ent_brand = tk.Entry(form_frame, width=30)
        self.ent_brand.pack(anchor="w", pady=(0, 10))
        
        tk.Label(form_frame, text="Model:", bg="#ffffff").pack(anchor="w", pady=2)
        self.ent_model = tk.Entry(form_frame, width=30)
        self.ent_model.pack(anchor="w", pady=(0, 10))
        
        tk.Label(form_frame, text="SN (Serial Number):", bg="#ffffff").pack(anchor="w", pady=2)
        self.ent_sn = tk.Entry(form_frame, width=30)
        self.ent_sn.pack(anchor="w", pady=(0, 10))
        
        tk.Label(form_frame, text="Description:", bg="#ffffff").pack(anchor="w", pady=2)
        self.ent_desc = tk.Entry(form_frame, width=30)
        self.ent_desc.pack(anchor="w", pady=(0, 10))
        
        tk.Label(form_frame, text="Assigned To:", bg="#ffffff").pack(anchor="w", pady=2)
        self.ent_user = tk.Entry(form_frame, width=30)
        self.ent_user.pack(anchor="w", pady=(0, 10))
        
        tk.Label(form_frame, text="Location:", bg="#ffffff").pack(anchor="w", pady=2)
        self.ent_loc = tk.Entry(form_frame, width=30)
        self.ent_loc.pack(anchor="w", pady=(0, 10))
        
        tk.Label(form_frame, text="Status:", bg="#ffffff").pack(anchor="w", pady=2)
        self.combo_status = ttk.Combobox(form_frame, width=27, values=["In Service", "In Storage", "In Repair", "Scrapped"])
        self.combo_status.current(0)
        self.combo_status.pack(anchor="w", pady=(0, 10))
        
        tk.Label(form_frame, text="Qty:", bg="#ffffff").pack(anchor="w", pady=2)
        self.ent_qty = tk.Entry(form_frame, width=30)
        self.ent_qty.insert(0, "1")
        self.ent_qty.pack(anchor="w", pady=(0, 10))
        
        tk.Label(form_frame, text="Date Acquired (YYYY-MM-DD):", bg="#ffffff").pack(anchor="w", pady=2)
        self.ent_date_acq = tk.Entry(form_frame, width=30)
        self.ent_date_acq.pack(anchor="w", pady=(0, 10))
        
        tk.Label(form_frame, text="Date Scrapped (YYYY-MM-DD):", bg="#ffffff").pack(anchor="w", pady=2)
        self.ent_date_scr = tk.Entry(form_frame, width=30)
        self.ent_date_scr.pack(anchor="w", pady=(0, 10))
        
        tk.Label(form_frame, text="Notes:", bg="#ffffff").pack(anchor="w", pady=2)
        self.ent_notes = tk.Entry(form_frame, width=30)
        self.ent_notes.pack(anchor="w", pady=(0, 20))
        
        # Utility Buttons
        btn_add = tk.Button(form_frame, text="Add / Save Asset", bg="#16a34a", fg="white", font=("Arial", 10, "bold"), width=24, command=self.add_asset)
        btn_add.pack(anchor="w", pady=4)
        
        btn_delete = tk.Button(form_frame, text="Delete Selected", bg="#dc2626", fg="white", font=("Arial", 10, "bold"), width=24, command=self.delete_asset)
        btn_delete.pack(anchor="w", pady=4)

        # Right Panel: Search Bar + Table Display View
        # FIXED: Changed padx=20, pady=20 to use frame structure sizing configuration
        table_frame = tk.Frame(self.root, bg="#f3f4f6")
        table_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Filter Configuration Header
        search_frame = tk.Frame(table_frame, bg="#f3f4f6")
        search_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(search_frame, text="Search Master Manifest:", font=("Arial", 10), bg="#f3f4f6").pack(side=tk.LEFT, padx=(0, 10))
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", lambda *args: self.load_data())
        self.ent_search = tk.Entry(search_frame, textvariable=self.search_var, width=40)
        self.ent_search.pack(side=tk.LEFT)
        
        # 14-Column Layout Architecture Matching the spreadsheet grid
        columns = ("asset_num", "category", "type", "brand", "model", "sn", "desc", "user", "location", "status", "qty", "date_acq", "date_scr", "notes")
        
        x_scroll = tk.Scrollbar(table_frame, orient=tk.HORIZONTAL)
        y_scroll = tk.Scrollbar(table_frame, orient=tk.VERTICAL)
        
        self.tree = ttk.Treeview(
            table_frame, 
            columns=columns, 
            show="headings", 
            xscrollcommand=x_scroll.set, 
            yscrollcommand=y_scroll.set
        )
        
        x_scroll.config(command=self.tree.xview)
        y_scroll.config(command=self.tree.yview)
        
        y_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(fill=tk.BOTH, expand=True)
        x_scroll.pack(fill=tk.X)
        
        # Explicit Mapping of Excel Column Headers
        headers = {
            "asset_num": "Asset Number", "category": "Category", "type": "Asset Type", 
            "brand": "Brand", "model": "Model", "sn": "SN", "desc": "Description", 
            "user": "Assigned to", "location": "Location", "status": "Status", 
            "qty": "Qty", "date_acq": "Date Acquired", "date_scr": "Date scrapped", "notes": "Notes"
        }
        for col, text in headers.items():
            self.tree.heading(col, text=text)
            self.tree.column(col, width=110, anchor="w")
            
        self.tree.column("qty", width=50, anchor="center")

        self.load_data()

    # --- SQL DATABASE ENGINE LOGIC ---
    
    def init_db(self):
        conn = sqlite3.connect("it_manifest.db")
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS manifest (
                asset_num TEXT PRIMARY KEY,
                category TEXT,
                asset_type TEXT,
                brand TEXT,
                model TEXT,
                sn TEXT,
                description TEXT,
                assigned_to TEXT,
                location TEXT,
                status TEXT,
                qty INTEGER,
                date_acquired TEXT,
                date_scrapped TEXT,
                notes TEXT
            )
        ''')
        conn.commit()
        conn.close()

    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        query = self.search_var.get().strip()
        conn = sqlite3.connect("it_manifest.db")
        cursor = conn.cursor()
        
        if query:
            sql = '''SELECT * FROM manifest WHERE 
                     asset_num LIKE ? OR brand LIKE ? OR model LIKE ? OR sn LIKE ? OR assigned_to LIKE ?'''
            like_val = f"%{query}%"
            cursor.execute(sql, (like_val, like_val, like_val, like_val, like_val))
        else:
            cursor.execute("SELECT * FROM manifest")
            
        rows = cursor.fetchall()
        conn.close()
        
        for row in rows:
            self.tree.insert("", tk.END, values=row)

    def add_asset(self):
        vals = (
            self.ent_asset_num.get().strip(), self.combo_category.get(), self.combo_type.get(),
            self.ent_brand.get().strip(), self.ent_model.get().strip(), self.ent_sn.get().strip(),
            self.ent_desc.get().strip(), self.ent_user.get().strip(), self.ent_loc.get().strip(),
            self.combo_status.get(), self.ent_qty.get().strip(), self.ent_date_acq.get().strip(),
            self.ent_date_scr.get().strip(), self.ent_notes.get().strip()
        )
        
        if not vals[0]:
            messagebox.showwarning("Input Missing", "You must provide an Asset Number!")
            return
            
        conn = sqlite3.connect("it_manifest.db")
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT OR REPLACE INTO manifest 
                (asset_num, category, asset_type, brand, model, sn, description, assigned_to, location, status, qty, date_acquired, date_scrapped, notes)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', vals)
            conn.commit()
            
            # Flush values out of entry modules upon file drop completion
            for entry in [self.ent_asset_num, self.ent_brand, self.ent_model, self.ent_sn, self.ent_desc, self.ent_user, self.ent_loc, self.ent_date_acq, self.ent_date_scr, self.ent_notes]:
                entry.delete(0, tk.END)
            self.ent_qty.delete(0, tk.END)
            self.ent_qty.insert(0, "1")
            
            self.load_data()
        except Exception as e:
            messagebox.showerror("Error", f"Could not save record: {e}")
        finally:
            conn.close()

    def delete_asset(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selection Missing", "Select a row from the spreadsheet view to delete.")
            return
            
        asset_num = self.tree.item(selected, "values")[0]
        if messagebox.askyesno("Confirm", f"Remove asset {asset_num} permanently?"):
            conn = sqlite3.connect("it_manifest.db")
            cursor = conn.cursor()
            cursor.execute("DELETE FROM manifest WHERE asset_num = ?", (asset_num,))
            conn.commit()
            conn.close()
            self.load_data()

if __name__ == "__main__":
    root = tk.Tk()
    app = ITInventoryApp(root)
    root.mainloop()