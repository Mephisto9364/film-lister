import json
import openpyxl
from openpyxl import Workbook
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter
from openpyxl.styles import Font, Alignment


def setup_sheet(sheet, headers: list, widths: dict):
    for idx, header in enumerate(headers, start=1):
        sheet.cell(row=1, column=idx, value=header)
        sheet.cell(row=1, column=idx).font = Font(bold=True)
        col_letter = get_column_letter(idx)
        w = widths.get(header)
        if w:
            sheet.column_dimensions[col_letter].width = w



class FilmManager:


    def __init__(self, filename="library.json"):
        self.filename = filename
        

    def _load(self): # Чтение
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                data = json.load(file)
                return data
        except(json.decoder.JSONDecodeError, FileNotFoundError):
            print("json.decoder.JSONDecodeError, FileNotFoundError")
            return []


    def _save(self, data): #Запись
        print(f"Записываем в файл: {self.filename}")
        with open(self.filename, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
        print("Файл успешно записан")


    def _is_duplicate(self, names) -> bool:
        films = self._load()

        for film in films:
            if film["name"] == names:
                return True
            
        return False

    
    def add_data(self, data: dict): #Добавление в конец файла
        films = self._load()

        if self._is_duplicate(data["name"]):
            print("Ошибка, фильм с таким названием уже есть!")
            return
        
        films.append(data)
        self._save(films)
        print("Сохранение выполнено")


    def delete(self, name: str):
        films = self._load()
        delete_idx = None

        for i in range(len(films)):
            if films[i]["name"] == name:
                delete_idx = i
                del films[delete_idx]
                self._save(films)
                print("Фильм удалён")
                break

        if delete_idx == None:
            print("Фильма с таким названием нет.")



    def show_all(self):
        films = self._load()

        print(json.dumps(films, indent=4, ensure_ascii=False))



    def create_xlsx(self, name_file: str):
        work_book = openpyxl.Workbook()

        sheet1 = work_book.active

        sheet1.title = "Films"

        
        #Создание шапки таблицы
        headers_films = [
            "Название",
            "Длительность",
            "Автор",
            "Оценка",
            "Год выхода",
            "Описание"
        ]
        widths_films = {
            "Название": 50,
            "Длительность": 15,
            "Оценка": 15,
            "Год выхода": 15,
            "Описание": 150,
        }

        setup_sheet(sheet1, headers_films, widths_films)

        
        #Создние второго листа

        sheet2 = work_book.create_sheet("Series")


        #Создание шапки таблицы
        headers_series = [
            "Название",
            "Длительность",
            "Автор",
            "Оценка",
            "Год выхода",
            "Сезонов",
            "Серий",
            "Описание"
        ]

        widths_films = {
            "Название": 50,
            "Длительность": 15,
            "Оценка": 15,
            "Год выхода": 15,
            "Описание": 150,
        }
        setup_sheet(sheet2, headers_series, widths_films)



        json_data = self._load()
        if not json_data:
            print("Ошибка! Данные для записи отсутствуют")
            return None
        for film in json_data:
            dur = film.get("duration")
            if dur is None:
                dur_valid = "-- : --"
            else:
                h = dur.get("hour")
                m = dur.get("minute")
                dur_valid = f"{h}:{m:02d}"
            if film["type"] == "Film":
                sheet1.append([film.get("name"), dur_valid, film.get("author"), film.get("rating"), film.get("year"), film.get("description")])

            else:
                sheet2.append([film.get("name"), dur_valid, film.get("author"), film.get("rating"), film.get("year"), film.get("season"), film.get("series"),film.get("description")])




        name_file = name_file + ".xlsx"
        work_book.save(name_file)

