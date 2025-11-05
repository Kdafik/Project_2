import pytest

from src.vacancy import Vacancy


@pytest.fixture
def vacancy_with_salary():
    return Vacancy(
        "Python Developer",
        "https://hh.ru/vacancy/123",
        {"from": 100000, "to": 150000, "currency": "RUR"},
        "Опыт работы с Python"
    )


@pytest.fixture
def vacancy_without_salary():
    return Vacancy(
        "Java Developer",
        "https://hh.ru/vacancy/456",
        None,
        "Опыт работы с Java"
    )


@pytest.fixture
def vacancy_partial_salary():
    return Vacancy(
        "JavaScript Developer",
        "https://hh.ru/vacancy/789",
        {"from": None, "to": 120000, "currency": "RUR"},
        "Опыт работы с JavaScript"
    )


def test_init(vacancy_with_salary, vacancy_without_salary, vacancy_partial_salary):
    assert vacancy_with_salary.name == "Python Developer"
    assert vacancy_with_salary.url == "https://hh.ru/vacancy/123"
    assert vacancy_with_salary.salary == {"from": 100000, "to": 150000, "currency": "RUR"}
    assert vacancy_with_salary.requirement == "Опыт работы с Python"

    assert vacancy_without_salary.salary == "не указана"
    assert vacancy_partial_salary.salary == {"from": 0, "to": 120000, "currency": "RUR"}


def test_str(vacancy_with_salary, vacancy_without_salary):
    assert str(vacancy_with_salary) == "Python Developer - {'from': 100000, 'to': 150000, 'currency': 'RUR'}"
    assert str(vacancy_without_salary) == "Java Developer - не указана"


def test_eq(vacancy_with_salary, vacancy_partial_salary, vacancy_without_salary):
    same_salary_vacancy = Vacancy(
        "Another Python Developer",
        "https://hh.ru/vacancy/999",
        {"from": 100000, "to": 150000, "currency": "RUR"},
        "Другой Python разработчик"
    )

    assert vacancy_with_salary == same_salary_vacancy
    assert vacancy_with_salary != vacancy_partial_salary
    assert vacancy_with_salary != vacancy_without_salary


def test_lt(vacancy_with_salary, vacancy_partial_salary, vacancy_without_salary):
    higher_salary_vacancy = Vacancy(
        "Senior Developer",
        "https://hh.ru/vacancy/888",
        {"from": 200000, "to": 250000, "currency": "RUR"},
        "Senior developer"
    )

    assert vacancy_with_salary < higher_salary_vacancy
    assert vacancy_partial_salary < vacancy_with_salary
    assert vacancy_without_salary < vacancy_with_salary


def test_gt(vacancy_with_salary, vacancy_partial_salary, vacancy_without_salary):
    lower_salary_vacancy = Vacancy(
        "Junior Developer",
        "https://hh.ru/vacancy/777",
        {"from": 50000, "to": 80000, "currency": "RUR"},
        "Junior developer"
    )

    assert vacancy_with_salary > lower_salary_vacancy
    assert vacancy_with_salary > vacancy_partial_salary
    assert vacancy_with_salary > vacancy_without_salary


def test_le_ge(vacancy_with_salary, vacancy_partial_salary):
    same_salary_vacancy = Vacancy(
        "Another Python Developer",
        "https://hh.ru/vacancy/999",
        {"from": 100000, "to": 150000, "currency": "RUR"},
        "Другой Python разработчик"
    )

    assert vacancy_with_salary <= same_salary_vacancy
    assert vacancy_with_salary >= same_salary_vacancy
    assert vacancy_partial_salary <= vacancy_with_salary


def test_comparison_with_no_salary(vacancy_with_salary, vacancy_without_salary):
    another_no_salary = Vacancy("No Salary", "url", None, "req")

    assert vacancy_without_salary == another_no_salary
    assert vacancy_without_salary < vacancy_with_salary
    assert vacancy_with_salary > vacancy_without_salary