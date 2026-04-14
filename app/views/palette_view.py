import tkinter as tk
from tkinter import ttk, messagebox
from storage import load_colors, save_colors
from models import ColorEntry

class PaletteView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        self.colors = load_colors()

        tk.Label(self, text="Palette").pack()

        tk.Button(
            self,
            text="Menu",
            command=lambda: controller.show_view("Menu")
        ).pack()

        ## Form ##
        self.name_entry = tk.Entry(self)
        self.name_entry.pack()

        self.hex_entry = tk.Entry(self)
        self.hex_entry.pack()

        self.group_entry = tk.Entry(self)
        self.group_entry.pack()

        tk.Button(self, text="Save", command=self.add_color).pack()

        ## Tree View ##
        self.tree = ttk.Treeview(self, columns=("Name", "Hex", "Group"), show="headings")

        for col in ("Name", "Hex", "Group"):
            self.tree.heading(col, text=col)
        self.tree.pack(fill="both", expand=True)

        self.refresh_tree()

    def add_color(self):
        name = self.name_entry.get().strip()
        hex_code = self.hex_entry.get().strip()
        group = self.group_entry.get().strip()

        if not name or not hex_code or not group:
            messagebox.showerror("Error", "Please fill in all fields.")
            return
    
        if not hex_code.startswith("#") or len(hex_code) != 7:
            messagebox.showerror("Error", "Hex code must look like #FFFFFF")
            return
        
        color = ColorEntry(
            name=name,
            hex_code=hex_code,
            group=group
        )

        self.colors.append(color)
        save_colors(self.colors)
        self.refresh_tree()

    def delete_color(self):
        pass

    def refresh_tree(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for color in self.colors:
            self.tree.insert("", "end", values=(
                color.name,
                color.hex_code,
                color.group
            ))