from src.models.my_csv import MyCSV
from src.views.frames.my_frame import MyFrame


class FileFrame:
    def __init__(self, my_frame: MyFrame, csv: MyCSV) -> None:
        self.__my_frame = my_frame
        my_frame.clean()
        window = my_frame.window
        window.title(csv.name)

        for line in csv.content:
            for content in line:
                print(content, sep="")
            print("")

        my_frame.keep_open()
