import pytest
from unittest.mock import Mock

from src.vacancies import Vacancies
from src.vacancy import Vacancy


@pytest.fixture
def mock_storage():
    return Mock()


@pytest.fixture
def mock_parser():
    return Mock()


@pytest.fixture
def vacancies(mock_storage, mock_parser):
    return Vacancies(mock_storage, mock_parser)


@pytest.fixture
def sample_vacancies():
    return [
        Vacancy("Python Developer", "url1", {"from": 100000, "to": 110000, "currency": "RUR"}, "Python exp"),
        Vacancy("Java Developer", "url2", {"from": 80000, "to": 120000, "currency": "RUR"}, "Java exp"),
        Vacancy("No Salary Dev", "url3", None, "No salary")
    ]


def test_get_vacancies(vacancies, sample_vacancies):
    vacancies.append(sample_vacancies)
    assert vacancies.get_vacancies() == sample_vacancies


def test_filter_by_name(vacancies, sample_vacancies):
    vacancies.append(sample_vacancies)
    vacancies.filter_by_name(["Python"])

    result = vacancies.get_vacancies()
    assert len(result) == 1
    assert result[0].name == "Python Developer"


def test_filter_by_salary(vacancies, sample_vacancies):
    vacancies.append(sample_vacancies)
    vacancies.filter_by_salary([90000, 130000])

    result = vacancies.get_vacancies()
    assert len(result) == 1
    assert result[0].name == "Python Developer"


def test_sort_vacancies(vacancies, sample_vacancies):
    vacancies.append(sample_vacancies)
    vacancies.sort()

    result = vacancies.get_vacancies()
    assert result[0].name == "No Salary Dev"
    assert result[2].name == "Java Developer"


def test_to_list(vacancies):
    data = [
        {
            "name": "Test Job",
            "url": "test_url",
            "salary": {"from": 50000, "to": 70000, "currency": "RUR"},
            "snippet": {"requirement": "test req"}
        }
    ]

    vacancies.to_list(data)

    result = vacancies.get_vacancies()
    assert len(result) == 1
    assert isinstance(result[0], Vacancy)
    assert result[0].name == "Test Job"


def test_filter_count(vacancies, sample_vacancies):
    vacancies.append(sample_vacancies)

    result = vacancies.filter_count(5)
    assert result == sample_vacancies

    result = vacancies.filter_count(2)
    assert result is vacancies
