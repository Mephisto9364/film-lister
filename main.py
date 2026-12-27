from entities import Duration, Film, TVseries
from manager import FilmManager


def ask_data(allow_name=None) -> dict:
    print("\n[1] Фильм\n[2] Сериал\n")
    while True:
        try:
            film_or_tv_series = int(input("Выберите операцию: "))
            print("\n")
            if film_or_tv_series == 1 or film_or_tv_series == 2:
                break
            else:
                print("\033[1;31m\nОшибка! Введено непредусмотренное значение\033[0m")
        except ValueError:
            print("\033[1;31m\nОшибка! Введено непредусмотренное значение\033[0m")

    while True:
        name = input("Введите название: ").strip()  
        if manager.exists(name) and name != allow_name:
            print("Ошибка! Запись с таким названием уже существует.")
            continue
        break

    duration = parse_duration()
    author = input("Введите Автора: ").strip()
    rating = input("Ваша оценка? /10: ").strip()
    rating = rating + "/10"
    description = input("Краткое описание фильма: ").strip()
    year = input("Год выхода?: ").strip()

    match film_or_tv_series:
        case 1:
            film = Film(
                name=name,
                duration=duration,
                author=author,
                rating=rating,
                year=year,
                description=description
            )
            return film.to_dict()
        case 2:
            season = input("Сколько сезонов в сериале?: ").strip()
            series = input("Сколько всего серий?: ").strip()
            tv_show = TVseries(
                name=name,
                duration=duration,
                author=author,
                rating=rating,
                year=year,
                description=description,
                season=season,
                series=series
            )
            return tv_show.to_dict()

        case _:
            print("\033[1;31m\nОшибка! введено непредусмотренное значение\033[0m")
            return None

        

def parse_duration() -> Duration | None:
    while True:
        text = input("Введите длительность (в формате ЧЧ:ММ т.е. 1:30): ").strip()
        if text == "":
            return None
        if ":" in text:
            parts = text.split(":")
        elif " " in text:
            parts = text.split(" ")
        elif "-" in text:
            parts = text.split("-")
        if len(parts) != 2:
            print("ошибка в вводе времени!")
            continue
        try:
            h = int(parts[0])
            m = int(parts[1])
            return Duration(hour=h, minute=m)   
        except ValueError:
            print("ошибка в вводе времени!")
            continue

manager = FilmManager()

while True:
    print("\n\n[1] Создание записи\n[2] Показать все записи\n[3] Обновление записи\n[4] Удаление Записи\n[5] Создать xlsx файл\n[0] Выход\n")

    try:
        operation = int(input("Выберите операцию: "))
        match operation:
            case 0:
                break
            case 1:
                data = ask_data()
                manager.add_data(data)
            case 2:
                manager.show_all()
            case 3:
                old_name = input("Введите название записи, которую нужно обновить: ").strip()
                if not manager.exists(old_name):
                    print("Записи с таким названием - НЕТ")
                    continue
                new_data = ask_data(old_name)
                if manager.update(old_name, new_data):
                    print("\nПерезапись успешна\n")
                else:
                    print("Непредвиденная ошибка перезаписи! Имя занято")
            case 4:
                name = input("Введите название записи, который хотите удалить: ").strip()
                manager.delete(name)
            case 5:
                name_file = input("Введите название файла: ")
                manager.create_xlsx(name_file)
            case _:
                print("\033[1;31m\nОшибка! введено непредусмотренное значение\033[0m")
    except ValueError:
        print("\033[1;31m\nОшибка! Используйте цифры (0,1,2,3,4,5)\033[0m")