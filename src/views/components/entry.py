import tkinter as tk
from src.views.themes import Themes


def Entry(panel: tk.Frame, row: int, column: int) -> tk.Entry:
    entry = tk.Entry(panel, font=(Themes.font_family, Themes.font_size))
    entry.grid(row=row, column=column, padx=16, pady=16)
    return entry
