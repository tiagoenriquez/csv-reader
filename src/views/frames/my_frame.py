import tkinter as tk


class MyFrame:
    def __init__(self) -> None:
        self.window = tk.Tk()
        self.window.update_idletasks()
        self.background = "#404040"
        self.foreground = "white"
        self.font_family = "serif"
        self.font_size = 12
        self.width = 1200
        self.height = 800
        x = (self.width - 1200) // 2
        y = (self.height - 800) // 2
        self.window.geometry(f"{self.width}x{self.height}+{x}+{y}")
        self.window.configure(background=self.background)

    def clean(self) -> None:
        for widget in self.window.winfo_children():
            widget.destroy()

    def keep_open(self) -> None:
        self.window.mainloop()
