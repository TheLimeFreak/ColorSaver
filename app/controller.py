import tkinter as tk

from views.menu_view import MenuView
from views.palette_view import PaletteView

class AppController:
  def __init__(self, root):
    self.root = root
    #self.model

    self.root.title("ColorSaver")
    self.root.geometry("500x350")

    container = tk.Frame(root)
    container.pack(fill="both", expand=True)

    container.grid_rowconfigure(0, weight=1)
    container.columnconfigure(0, weight=1)

    self.views = {
      "Menu": MenuView(container, self),
      "Palette": PaletteView(container, self)
    }

    for view in self.views.values():
      view.grid(row=0, column=0, sticky="nswe")

    self.show_view("Menu")

  def show_view(self, name: str):
    self.views[name].tkraise()