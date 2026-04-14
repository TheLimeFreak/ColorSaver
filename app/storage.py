import json
import os
from dataclasses import asdict
from models import ColorEntry

FILE_PATH = "data/colors.json"

def load_colors():
  if not os.path.exists(FILE_PATH):
    return []
  
  with open(FILE_PATH, "r", encoding="utf-8") as f:
    data = json.load(f)
  
  return [ColorEntry(**item) for item in data]

def save_colors(colors):
  os.makedirs("data", exist_ok=True)

  with open(FILE_PATH, "w", encoding="utf-8") as f:
    json.dump([asdict(color) for color in colors], f, indent=4)
