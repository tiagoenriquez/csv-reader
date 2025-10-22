from tkinter import filedialog
from tkinter import messagebox
from src.views.components.button import Button
from src.views.components.choosed_file_entry import ChoosedFileEntry
from src.views.components.main_panel import MainPanel
from src.views.components.panel import Panel
from src.views.frames.my_frame import MyFrame
from src.views.frames.delimiter_selector_frame import DelimiterSelectionFrame


class FileSelectionFrame:
    def __init__(self, my_frame: MyFrame) -> None:
        self.__my_frame = my_frame
        my_frame.clean()
        window = my_frame.window
        window.title("Seletor de arquivo")
        panel = MainPanel(window)

        file_panel = Panel(panel, 0, 0)
        Button(file_panel, "Selecionar arquivo", self.__choose_file, 0, 0)
        self.__file_entry = ChoosedFileEntry(file_panel, 0, 1)

        button_panel = Panel(panel, 1, 0)
        Button(button_panel, "Selecionar separador", self.__select_delimiter, 0, 0)

        my_frame.keep_open()

    def __choose_file(self) -> None:
        file_path = filedialog.askopenfilename(
            initialdir="/",
            title="Selecione um CSV",
            filetypes=(("Arquivos CSV", ".csv"),)
        )
        if file_path:
            self.__file_entry.config(state="normal")
            self.__file_entry.insert(0, file_path)
            self.__file_entry.config(state="readonly")

    def __select_delimiter(self) -> None:
        file_name = self.__file_entry.get()
        if file_name != "":
            DelimiterSelectionFrame(self.__my_frame, self.__file_entry.get())
        else:
            messagebox.showerror("Erro", "O arquivo não foi informado")
