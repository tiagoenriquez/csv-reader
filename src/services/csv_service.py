import chardet
import csv
import os
from src.models.my_csv import MyCSV


class CSVService:
    @staticmethod
    def find_path(file_name: str) -> str:
        if not file_name.lower().endswith(".csv"):
            raise Exception("Formato de arquivo inválido")
        if not os.path.isfile(file_name):
            raise Exception("Arquivo inválido ou inexistente")
        return os.path.abspath(file_name)
    
    @staticmethod
    def read(my_csv: MyCSV) -> MyCSV:
        with open(my_csv.name, "rb") as file:
            encoding = chardet.detect(file.read(100000))['encoding']
        if not encoding:
            encoding = "utf-8"
        with open(my_csv.name, newline="", encoding=encoding) as file:
            reader = csv.reader(file, delimiter=my_csv.delimiter)
            for i, row in enumerate(reader):
                if my_csv.first_line <= i <= my_csv.last_line:
                    my_csv.content.append(row)
        return my_csv
