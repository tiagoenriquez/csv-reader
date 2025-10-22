import tkinter as tk
from src.views.themes import Themes


def Panel(main_panel: tk.Frame, row: int, column: int) -> tk.Frame:
    panel = tk.Frame(main_panel)
    panel.configure(bg=Themes.background)
    panel.grid(row=row, column=column, padx=16, pady=16)
    return panel
