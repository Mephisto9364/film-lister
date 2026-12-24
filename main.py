from entities import Duration, Film, TVseries
from manager import FilmManager

manager = FilmManager()
def parse_duration() -> Duration | None:
    while True:
        text = input("Введите длительность фильма (в формате ЧЧ:ММ т.е. 1:30): ").strip()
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
operation = ""
while operation != 0:
    print("\n\n[1] Создание записи\n[2] Удаление Записи\n[3] Показать все записи\n[0] Выход\n")
    try:
        operation = int(input("Выберите операцию: "))
        match operation:
            case 0:
                pass
            case 1:
                name_film = input("Введите название фильма: ")
                duration_film = parse_duration()
                author_film = input("Введите Автора фильма: ")
                rating = input("Ваша оценка фильма? /10: ")
                rating_film = rating + "/10"
                year_film = None
                while type(year_film) is not int:
                    try:
                        year_film = int(input("Год выхода фильма?: "))
                    except ValueError:
                        print("\033[1;31mОшибка! Ввод года выхода фильма обязан быть в числовом формате ( Например 2000 )\033[0m")
                film = Film(
                    name=name_film,
                    duration=duration_film,
                    author=author_film,
                    rating=rating_film,
                    year=year_film
                )
                manager.add_data(film.to_dict())
            case 2:
                name_film = input("Введите название фильма, который хотите удалить: ").strip()
                manager.delete(name_film)
            case 3:
                manager.show_all()
            case _:
                print("\033[1;31m\nОшибка! введено непредусмотренное значение\033[0m")
    except ValueError:
        print("\033[1;31m\nОшибка! Используйте цифры (0,1,2,3)\033[0m")