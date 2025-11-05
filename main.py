from src.external_api import HH
from src.json_data_storage import JsonDataStorage
from src.vacancies import Vacancies

if __name__ == "__main__":
    data_storage = JsonDataStorage("data/vacancies.json")
    parser = HH()
    hh_vacancies = Vacancies(data_storage, parser)
    hh_vacancies.load_vacancies("Python")

    filter_words = "Python".split(" ")  # input("Введите ключевые слова для фильтрации вакансий: ").split(" ")
    salary_range = "40000 - 100000".split(
        " - ")  # input("Введите диапазон зарплат: ").split(" - ")  # Пример: 100000 - 150000
    salary_range = list(map(int, salary_range))
    top_n = 10  # int(input("Введите количество вакансий для вывода в топ N: "))

    hh_vacancies.filter_by_name(filter_words).filter_by_salary(salary_range).sort(True).filter_count(top_n)

    hh_vacancies.print()
