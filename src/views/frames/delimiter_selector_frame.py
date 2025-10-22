from tkinter import messagebox
from src.models.my_csv import MyCSV
from src.services.csv_service import CSVService
from src.views.components.button import Button
from src.views.components.entry import Entry
from src.views.components.label import Label
from src.views.components.main_panel import MainPanel
from src.views.components.panel import Panel
from src.views.frames.file_frame import FileFrame
from src.views.frames.my_frame import MyFrame


class DelimiterSelectionFrame:
    def __init__(self, my_frame: MyFrame, file_path: str) -> None:
        from src.views.frames.file_selection_frame import FileSelectionFrame
        self.__my_frame = my_frame

        try:
            self.__file_path = CSVService.find_path(file_path)

            my_frame.clean()
            window = my_frame.window
            window.title("Seletor de Separador")
            panel = MainPanel(window)

            separator_panel = Panel(panel, 0, 0)
            Label(separator_panel, "Separar por", 0, 0)
            self.__entry = Entry(separator_panel, 0, 1)

            button_panel = Panel(panel, 1, 0)
            Button(button_panel, "Abrir arquivo", self.__open_file, 0, 0)

            my_frame.keep_open()
        except Exception as exception:
            messagebox.showerror("Erro", exception.args[0])
            FileSelectionFrame(self.__my_frame)

    def __open_file(self) -> None:
        try:
            my_csv = MyCSV(self.__file_path, self.__entry.get(), 0)
            FileFrame(self.__my_frame, CSVService.read(my_csv))
        except Exception:
            messagebox.showerror("Erro", f"Não foi possível abrir {self.__file_path}")
