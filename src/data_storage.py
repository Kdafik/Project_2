from abc import ABC, abstractmethod


class DataStorage(ABC):
    @abstractmethod
    def __init__(self, path: str):
        pass

    @abstractmethod
    def write_vacancies(self, vacancies):
        pass

    @abstractmethod
    def read_vacancies(self) -> list:
        pass
