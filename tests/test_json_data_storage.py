import pytest
import json
import os

from src.json_data_storage import JsonDataStorage
from src.vacancy import Vacancy


@pytest.fixture
def storage(tmp_path):
    test_file = tmp_path / "test_vacancies.json"
    return JsonDataStorage(str(test_file))


@pytest.fixture
def sample_vacancies():
    return [
        Vacancy("Python Developer", "url1", {"from": 100000, "to": 150000, "currency": "RUR"}, "req1"),
        Vacancy("Java Developer", "url2", {"from": 120000, "to": None, "currency": "RUR"}, "req2"),
        Vacancy("No Salary Developer", "url3", None, "req3")
    ]


def test_init(storage, tmp_path):
    assert storage.path == str(tmp_path / "test_vacancies.json")


def test_write_vacancies(storage, sample_vacancies):
    storage.write_vacancies(sample_vacancies)

    assert os.path.exists(storage.path)

    with open(storage.path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    assert len(data) == 3
    assert data[0]["name"] == "Python Developer"
    assert data[0]["salary"]["from"] == 100000
    assert data[1]["salary"]["to"] == 0
    assert data[2]["salary"] == 'не указана'


def test_read_vacancies(storage, sample_vacancies):
    storage.write_vacancies(sample_vacancies)

    vacancies_data = storage.read_vacancies()

    assert len(vacancies_data) == 3
    assert vacancies_data[0]["name"] == "Python Developer"
    assert vacancies_data[0]["url"] == "url1"


def test_read_nonexistent_file(storage):
    vacancies_data = storage.read_vacancies()
    assert vacancies_data == [{}]


def test_read_empty_file(storage, tmp_path):
    empty_file = tmp_path / "empty.json"
    empty_file.write_text("")
    storage.path = str(empty_file)

    vacancies_data = storage.read_vacancies()
    assert vacancies_data == [{}]


def test_read_valid_json(storage, tmp_path):
    valid_file = tmp_path / "valid.json"
    valid_data = [
        {
            "name": "Manual Job",
            "url": "manual_url",
            "salary": {"from": 80000, "to": 100000, "currency": "RUR"},
            "snippet": {"requirement": "manual requirement"}
        }
    ]

    with open(valid_file, 'w', encoding='utf-8') as f:
        json.dump(valid_data, f)

    storage.path = str(valid_file)
    vacancies_data = storage.read_vacancies()

    assert len(vacancies_data) == 1
    assert vacancies_data[0]["name"] == "Manual Job"


def test_write_and_read_consistency(storage):
    test_vacancies = [
        Vacancy("Test Job", "test_url", {"from": 50000, "to": 70000, "currency": "RUR"}, "test req")
    ]

    storage.write_vacancies(test_vacancies)

    read_data = storage.read_vacancies()

    assert len(read_data) == 1
    assert read_data[0]["name"] == "Test Job"
    assert read_data[0]["salary"]["from"] == 50000


def test_read_file_with_json_decode_error(storage, tmp_path):
    invalid_file = tmp_path / "invalid.json"
    invalid_file.write_text("not a json at all")
    storage.path = str(invalid_file)

    vacancies_data = storage.read_vacancies()
    assert vacancies_data == [{}]
