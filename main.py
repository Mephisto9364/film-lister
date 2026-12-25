from entities import Duration, Film, TVseries
from manager import FilmManager


manager = FilmManager()
def parse_duration() -> Duration | None:
    while True:
        text = input("Введите длительность (в формате ЧЧ:ММ т.е. 1:30): ").strip()
        if text == "":
            return None
        parts = text.split(":")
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
while True:
    print("\n\n[1] Создание записи\n[2] Удаление Записи\n[3] Показать все записи\n[4] Создать xlsx файл\n[0] Выход\n")
    try:
        operation = int(input("Выберите операцию: "))
        match operation:
            case 0:
                break
            case 1:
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
                name = input("Введите название: ").strip()
                duration = parse_duration()
                author = input("Введите Автора: ").strip()
                rating = input("Ваша оценка? /10: ").strip()
                rating = rating + "/10"
                description = input("Краткое описание фильма: ").strip()
                while True:
                    try:
                        realese_year = int(input("Год выхода?: "))
                        break
                    except ValueError:
                        print("\033[1;31m\nОшибка! Ввод года выхода фильма обязан быть в числовом формате ( Например 2000 )\033[0m")
                match film_or_tv_series:
                    case 1:
                        film = Film(
                            name=name,
                            duration=duration,
                            author=author,
                            rating=rating,
                            year=realese_year,
                            description=description
                        )
                        manager.add_data(film.to_dict())
                        print("Запись успешна!")
                    case 2:
                        while True:
                            try:
                                season = int(input("Сколько сезонов в сериале?: "))
                                break
                            except ValueError:
                                print("\033[1;31m\nОшибка! Введено непредусмотренное значение\033[0m")
                        while True:
                            try:
                                series = int(input("Сколько всего серий?: "))
                                break
                            except ValueError:
                                print("\033[1;31m\nОшибка! Введено непредусмотренное значение\033[0m")
                        tvseries = TVseries(
                            name=name,
                            duration=duration, # временно длительность также вводится как у фильма, потом сделать обёртку для сериала
                            author=author,
                            rating=rating,
                            year=realese_year,
                            description=description,
                            season=season,
                            series=series
                        )
                        manager.add_data(tvseries.to_dict())
                    case _:
                        print("\033[1;31m\nОшибка! введено непредусмотренное значение\033[0m")
            case 2:
                name = input("Введите название фильма, который хотите удалить: ").strip()
                manager.delete(name)
            case 3:
                manager.show_all()
            case 4:
                name_file = input("Введите название файла: ")
                manager.create_xlsx(name_file)
            case _:
                print("\033[1;31m\nОшибка! введено непредусмотренное значение\033[0m")
    except ValueError:
        print("\033[1;31m\nОшибка! Используйте цифры (0,1,2,3)\033[0m")