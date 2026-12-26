# Вспомогательный класс для длительности
class Duration:
    hour: int
    minute: int
    

    def __init__(self, hour: int = 0, minute: int = 0):
        total = hour * 60 + minute
        self.hour = total // 60
        self.minute = total % 60

    
    def __str__(self):
        return f"{self.hour}:{self.minute:02d}"


    def to_dict(self):
        return {
            "hour": self.hour,
            "minute": self.minute
        }


class Film:
    name: str
    duration: Duration 
    author: str
    rating: str
    year: str
    description: str


    def __init__(self, name, duration = None, author = '-', rating = "-", year = "-", description = "-"):
        self.set_data(name, duration, author, rating, year, description)


    def __str__(self):
        return f"Название: {self.name}\nГод выхода: {self.year}\nОценка: {self.rating}\nДлительность: {self.duration}"
    
    
    def set_data(self, name, duration = None, author = '-', rating = "-", year = "-", description = "-"):
        self.name = name
        self.duration = duration
        self.author = author
        self.rating = rating
        self.year = year
        self.description = description


    def to_dict(self):
        return {
            "type": "Film",
            "name": self.name,
            "duration": self.duration.to_dict() if self.duration else None,
            "author": self.author,
            "rating": self.rating,
            "year": self.year,
            "description": self.description,
        }


    
class TVseries(Film):
    season: int
    series: int


    def __init__(self, name, duration = None, author = '-', rating = "-", year = "-", description = "-", season = "-", series = "-"):
        super().__init__(name, duration=duration, author=author, rating=rating, year=year, description=description)
        self.season = season    
        self.series = series


    def __str__(self):
        return f"Название: {self.name}\nГод выхода: {self.year}\nОценка: {self.rating}\nДлительность: {self.duration}\nСезонов: {self.season}"

    
    def set_data(self, name, duration = None, author = '-', rating = "-", year = "-", description = "-", season = "-", series = "-"):
        super(TVseries, self).set_data(name, duration, author, rating, year, description)
        self.season = season    
        self.series = series


    def to_dict(self):
        return {
            "type": "TVseries",
            "name": self.name,
            "duration": self.duration.to_dict() if self.duration else None,
            "author": self.author,
            "rating": self.rating,
            "year": self.year,
            "description": self.description,
            "season": self.season,
            "series": self.series
        }
