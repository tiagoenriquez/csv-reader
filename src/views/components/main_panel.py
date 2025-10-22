import tkinter as tk
from src.views.themes import Themes


def MainPanel(window: tk.Tk) -> tk.Frame:
    panel = tk.Frame(window)
    panel.configure(bg=Themes.background)
    panel.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
    return panel
