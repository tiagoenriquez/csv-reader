import tkinter as tk
from typing import Callable
from src.views.themes import Themes


def Button(
    panel: tk.Frame,
    text: str,
    event: Callable[[], None],
    row: int,
    column: int
) -> tk.Button:
    def on_return(_: tk.Event) -> None:
        event()

    button = tk.Button(
        panel,
        text=text,
        command=event,
        cursor="hand2",
        bg=Themes.background,
        fg=Themes.foreground,
        font=(Themes.font_family, Themes.font_size)
    )
    button.grid(row=row, column=column, padx=16, pady=16)
    button.bind("<Return>", on_return)
    return button
