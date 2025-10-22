import tkinter as tk
from src.views.themes import Themes


def ChoosedFileEntry(panel: tk.Frame, row: int, column: int) -> tk.Entry:
    label = tk.Entry(panel, state="readonly", font=(Themes.font_family, Themes.font_size), width=64)
    label.grid(row=row, column=column, padx=16, pady=16)
    return label
