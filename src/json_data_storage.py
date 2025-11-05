import json
import os
from json import JSONDecodeError

from src.data_storage import DataStorage
from src.vacancy import Vacancy


class JsonDataStorage(DataStorage):
    def __init__(self, path: str):
        self.path = path

    def write_vacancies(self, vacancies: list[Vacancy]):
        data = []
        for vacancy in vacancies:
            if vacancy.salary == "Не указана": vacancy.salary = None
            data.append({
                "name": vacancy.name,
                "url": vacancy.url,
                "salary": vacancy.salary,
                "snippet": {"requirement": vacancy.requirement}
            })
        with open(self.path, 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    def read_vacancies(self) -> list[dict]:
        try:
            with open(self.path, encoding='utf-8') as f:
                if os.path.getsize(self.path) == 0:
                    return [{}]
                data = json.load(f)
        except FileNotFoundError:
            return [{}]
        except JSONDecodeError:
            return [{}]

        if type(data) is not list:
            return [{}]

        return data
