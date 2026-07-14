import tkinter as tk

class gui402:
    def __init__(self, root):
        self.root = root
        self.root.title("402 GQ")
        self.root.geometry("900x600")

        self.label = tk.Label(root, text="402 GQ Street Racing")
        self.label.pack(padx=20, pady=20)




if __name__ =="__main__":
        root = tk.Tk()
        app = gui402(root)
        root.mainloop()
