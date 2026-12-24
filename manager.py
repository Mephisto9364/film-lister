import json
class FilmManager:


    def __init__(self, filename='library.json'):
        self.filename = filename
        

    def _load(self): # Чтение
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                data = json.load(file)
                return data
        except(json.decoder.JSONDecodeError, FileNotFoundError):
            print('json.decoder.JSONDecodeError, FileNotFoundError')
            return []


    def _save(self, data): #Запись
        print(f"Записываем в файл: {self.filename}")
        with open(self.filename, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
        print("Файл успешно записан")


    def _is_duplicate(self, names) -> bool:
        films = self._load()

        for film in films:
            if film['name'] == names:
                return True
            
        return False

    
    def add_data(self, data: dict): #Добавление в конец файла
        films = self._load()

        if self._is_duplicate(data['name']):
            print('Ошибка, фильм с таким названием уже есть!')
            return None
        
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
                print('Фильм удалён')
                break

        if delete_idx == None:
            print('Фильма с таким названием нет.')



    def show_all(self):
        films = self._load()

        print(json.dumps(films, indent=4, ensure_ascii=False))
