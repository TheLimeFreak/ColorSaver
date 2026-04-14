import tkinter as tk
from ui import ColorApp

class ColorLauncher:
  def __init__(self):
    self.root = tk.Tk()
    self.app = ColorApp(self.root)

  def run(self):
    self.root.mainloop()

if __name__ == "__main__":
  ColorLauncher().run()