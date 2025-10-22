import tkinter as tk
from src.views.themes import Themes


def Label(panel: tk.Frame, text: str, row: int, column: int) -> tk.Label:
    label = tk.Label(
        panel,
        text=text,
        bg=Themes.background,
        fg=Themes.foreground,
        font=(Themes.font_family, Themes.font_size)
    )
    label.grid(row=row, column=column, padx=16, pady=16)
    return label
