import tkinter as tk

class MenuView(tk.Frame):
  def __init__(self, parent, controller):
    super().__init__(parent)
    self.controller = controller

    tk.Label(self, text="Menu").pack()

    tk.Button(
      self,
      text="Go to ...",
      command=lambda: controller.show_view("Palette")
    ).pack()