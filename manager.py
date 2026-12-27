import json
import os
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

def ask_yn(text: str) -> bool:
    while True:
        answer = input(text).strip().lower()
        if answer == 'y':
            return True
        elif answer == 'n':
            return False
        print("Please enter 'y' or 'n'.")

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


    def exists(self, name) -> bool:
        films = self._load()

        for film in films:
            if film["name"] == name:
                return True
            
        return False

    
    def add_data(self, data: dict): #Добавление в конец файла
        films = self._load()

        if self.exists(data["name"]):
            print("Ошибка, фильм с таким названием уже есть!")
            return
        
        films.append(data)
        self._save(films)
        print("Сохранение выполнено")

    def update(self, name: str, new_data): #ДОДЕЛАТЬ!!!
        data = self._load()
        idx_old_name = None
        if new_data["name"] != name and self.exists(new_data["name"]):
            print("Ошибка! Такое имя уже существует")
            return False
        
        for i in range(len(data)):
            if data[i]["name"] == name:
                idx_old_name = i
                data[idx_old_name] = new_data
                break
            return False
        if idx_old_name is None:
            print("Ошибка! Индекс записи не найден")
        self._save(data)
        print("Запись обновлена")
        return True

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
        # ПЛАН: Потом сделать проверку на наличие файла с такимже названием в директории, чтобы не было проблем с перезаписью xlsx
        name_file = name_file.strip()
        if not name_file:
            name_file = "NoName"
        if os.path.exists(name_file) or os.path.exists(name_file.strip() + ".xlsx"):
            update = ask_yn("Файл с таким названием уже существует! Хотите его перезаписать? (y/n): ")
            if not update:
                print("Создание файла отменено.")
                return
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
            "Оценка": 40,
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
            "Оценка": 40,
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
            desc = film.get("description")
            rating = film.get("rating")
            if desc is None:
                desc = ""
            if rating is None:
                rating = ""
            if dur is None:
                dur_valid = "-- : --"
            else:
                h = dur.get("hour")
                m = dur.get("minute")
                dur_valid = f"{h}:{m:02d}"
                
            if film["type"] == "Film":
                sheet1.append([film.get("name"), dur_valid, film.get("author"), rating, film.get("year"), desc])

                if len(rating) > 50 or len(desc) > 200:
                    sheet1.row_dimensions[sheet1.max_row].height = 90
                elif len(rating) > 20 or len(desc) > 90:
                    sheet1.row_dimensions[sheet1.max_row].height = 60
                sheet1[f"A{sheet1.max_row}"].alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
                sheet1[f"B{sheet1.max_row}"].alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
                sheet1[f"D{sheet1.max_row}"].alignment = Alignment(wrap_text=True, vertical="top")
                sheet2[f"E{sheet1.max_row}"].alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
                sheet1[f"F{sheet1.max_row}"].alignment = Alignment(wrap_text=True, vertical="top")
                    

            else:
                sheet2.append([film.get("name"), dur_valid, film.get("author"), rating, film.get("year"), film.get("season"), film.get("series"), desc])

                if len(rating) > 50 or len(desc) > 200:
                    sheet2.row_dimensions[sheet2.max_row].height = 90
                elif len(rating) > 20 or len(desc) > 90:
                    sheet2.row_dimensions[sheet2.max_row].height = 60
                sheet2[f"A{sheet2.max_row}"].alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
                sheet2[f"B{sheet2.max_row}"].alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
                sheet2[f"D{sheet2.max_row}"].alignment = Alignment(wrap_text=True, vertical="top")
                sheet2[f"E{sheet2.max_row}"].alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
                sheet2[f"F{sheet2.max_row}"].alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
                sheet2[f"G{sheet2.max_row}"].alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
                sheet1[f"H{sheet2.max_row}"].alignment = Alignment(wrap_text=True, vertical="top")
            



        name_file = name_file + ".xlsx"
        work_book.save(name_file)

