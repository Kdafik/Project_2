from src.data_storage import DataStorage
from src.parser import Parser
from src.vacancy import Vacancy


class Vacancies:
    def __init__(self, data_storage: DataStorage, parser: Parser):
        self.__data_storage = data_storage
        self.__parser = parser
        self.__vacancies = []

    def append(self, vacancy: Vacancy):
        self.__vacancies.append(vacancy)

    def append(self, vacancies: list[Vacancy]):
        self.__vacancies.extend(vacancies)

    def get_vacancies(self):
        return self.__vacancies

    def filter_by_name(self, filter_words: list[str]):
        result = []
        for vacancy in self.__vacancies:
            for word in filter_words:
                if word.lower() in vacancy.name.lower():
                    result.append(vacancy)

        self.__vacancies = result

        return self

    def filter_by_salary(self, filter_salary: list[int]):
        result = []
        for vacancy in self.__vacancies:
            if type(vacancy.salary) is str:
                continue
            if filter_salary[0] <= vacancy.salary["from"] <= filter_salary[1]\
                    and filter_salary[0] <= vacancy.salary["to"] <= filter_salary[1]:
                result.append(vacancy)

        self.__vacancies = result

        return self

    def filter_count(self, count: int):
        if len(self.__vacancies) <= count:
            return self.__vacancies
        return self

    def load_vacancies(self, keyword: str):
        self.to_list(self.__parser.load_vacancies(keyword))
        self.write_vacancies()

    def write_vacancies(self):
        self.__data_storage.write_vacancies(self.__vacancies)

    def read_vacancies(self):
        self.to_list(self.__data_storage.read_vacancies())

    def to_list(self, vacancies: list[dict]):
        for vacancy in vacancies:
            name = vacancy.get("name")
            url = vacancy.get("url")
            salary = vacancy.get("salary")
            requirement = vacancy.get("snippet").get("requirement")
            self.__vacancies.append(Vacancy(name=name, url=url, salary=salary, requirement=requirement))

    def sort(self, reverse=False):
        self.__vacancies.sort(reverse=reverse)

        return self

    def print(self):
        for vacancy in self.__vacancies:
            name = vacancy.name
            salary = vacancy.salary
            if type(salary) is str or salary is None:
                print(f"{name}: {salary}, {vacancy.url}")
            else:
                salary_from = salary["from"]
                salary_to = salary["to"]
                currency = salary["currency"]
                if salary_from == 0 and salary_to != 0:
                    print(f"{name}: {salary_to} {currency}, {vacancy.url}")
                elif salary_to == 0 and salary_from != 0:
                    print(f"{name}: {salary_from} {currency}, {vacancy.url}")
                elif salary_to == 0 and salary_from == 0:
                    print(f"{name}: зарплата не указана, {vacancy.url}")
                else:
                    print(f"{name}: {salary_from} - {salary_to} {currency}, {vacancy.url}")
