import tkinter as tk
from tkinter import messagebox, ttk

colors = []

def save_color():
  name = name_entry.get().strip()
  hex_code = hex_entry.get().strip()
  group = group_entry.get().strip()

  if not name or not hex_code or not group:
    messagebox.showerror("Error", "Please fill in all fields.")
    return
  
  if not hex_code.startswith("#") or len(hex_code) != 7:
    messagebox.showerror("Error", "Hex code must look like #FFFFFF")
    return
  
  color = {
    "name": name,
    "hex": hex_code,
    "group": group
  }

  colors.append(color)

  tree.insert("", "end", values=(name, hex_code, group))

  name_entry.delete(0, tk.END)
  hex_entry.delete(0, tk.END)
  group_entry.delete(0, tk.END)

root = tk.Tk()
root.title("Color Saver")
root.geometry("500x350")

tk.Label(root, text="Color Name").pack()
name_entry = tk.Entry(root)
name_entry.pack(fill="x", padx=10)

tk.Label(root, text="Hex Code").pack()
hex_entry = tk.Entry(root)
hex_entry.pack(fill="x", padx=10)

tk.Label(root, text="Group").pack()
group_entry = tk.Entry(root)
group_entry.pack(fill="x", padx=10)

tk.Button(root, text="Save Color", command=save_color).pack(pady=10)

tree = ttk.Treeview(root, columns=("Name", "Hex", "Group"), show="headings")
tree.heading("Name", text="Name")
tree.heading("Hex", text="Hex")
tree.heading("Group", text="Group")
tree.pack(fill="both", expand=True, padx=10, pady=10)

root.mainloop()