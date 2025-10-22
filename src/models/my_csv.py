from src.enums.encodings_enum import Encoding


class MyCSV:
    def __init__(self, name: str, delimiter: str, first_line: int) -> None:
        self.name = name
        self.content: list[list[str]] = []
        self.first_line = first_line
        self.last_line = first_line + 39
        self.delimiter = delimiter
