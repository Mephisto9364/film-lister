# Вспомогательный класс для длительности
class Duration:
    hour: int
    minute: int
    

    def __init__(self, hour: int = 0, minute: int = 0):
        total = hour * 60 + minute
        self.hour = total // 60
        self.minute = total % 60

    
    def __str__(self):
        # --- Склонение минут (0–59) ---
        min_rem = self.minute % 10
        min_tens = self.minute // 10

        if min_tens == 1:
            minute_str = f"{self.minute} минут"
        elif min_rem == 1:
            minute_str = f"{self.minute} минута"
        elif 2 <= min_rem <= 4:
            minute_str = f"{self.minute} минуты"
        else:
            minute_str = f"{self.minute} минут"

        # --- Склонение часов (любое число >= 0) ---
        hour_two_digits = self.hour % 100  # Берём последние две цифры
        hour_rem = self.hour % 10          # Последняя цифра

        if 11 <= hour_two_digits <= 19:
            hour_str = f"{self.hour} часов"
        elif hour_rem == 1:
            hour_str = f"{self.hour} час"
        elif 2 <= hour_rem <= 4:
            hour_str = f"{self.hour} часа"
        else:
            hour_str = f"{self.hour} часов"

        # --- Собираем результат ---
        if self.hour == 0:
            return minute_str
        elif self.minute == 0:
            return hour_str
        else:
            return f"{hour_str} {minute_str}"


    def to_dict(self):
            return {
                'hour': self.hour,
                'minute': self.minute
            }

class Film:
    name: str
    duration: Duration 
    author: str
    rating: str
    year: int
    description: str


    def __init__(self, name, duration = None, author = '-', rating = None, year = None, description = None):
        self.set_data(name, duration, author, rating, year, description)
        # self.print_data() # Отладка

        # Убрать когда будет UI, выводит в консоль созданный объект и его атрибуты
        # Добавить в конструктор __init__ метод добавления в БД


    def __str__(self):
        return f'Название: {self.name}\nГод выхода: {self.year}\nОценка: {self.rating}\nДлительность: {self.duration}'
    
    
    def set_data(self, name, duration = None, author = '-', rating = None, year = None, description = None):
        self.name = name
        self.duration = duration
        self.author = author
        self.rating = rating
        self.year = year
        self.description = description


    def to_dict(self):
        return {
            'type': 'Film',
            'name': self.name,
            'duration': self.duration.to_dict() if self.duration else None,
            'author': self.author,
            'rating': self.rating,
            'year': self.year,
            'description': self.description,
        }

    # def print_data(self):
    #     print(' Название:',self.name,'\n','Год выхода: ', self.year,'\n','Оценка:     ',self.rating,'\nДлительность: ', self.duration, '\nОписание: ')
    

class TVseries(Film):
    season: int
    series: int
    mid_duration: Duration #Реализовать потом подсчет средней длительности серии

    def __init__(self, name, duration = None, author = '-', rating = None, year = None, description = None, season = None, series = None):
        super().__init__(name, duration=duration, author=author, rating=rating, year=year, description=description)
        self.season = season    
        self.series = series
        # self.print_data() # Отладка


    def __str__(self):
        return f'Название: {self.name}\nГод выхода: {self.year}\nОценка: {self.rating}\nДлительность: {self.duration}\nСезонов: {self.season}'

    
    def set_data(self, name, duration = None, author = '-', rating = None, year = None, description = None, season = None, series = None):
        super(TVseries, self).set_data(name, duration, author, rating, year, description)
        self.season = season    
        self.series = series

    def to_dict(self):
        return {
            'type': 'TVseries',
            'name': self.name,
            'duration': self.duration.to_dict() if self.duration else None,
            'author': self.author,
            'rating': self.rating,
            'year': self.year,
            'description': self.description,
            'season': self.season,
            'series': self.series
        }
