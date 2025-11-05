import pytest
from unittest.mock import Mock, patch

from src.external_api import HH


@pytest.fixture
def hh_parser():
    return HH()


def test_init(hh_parser):
    assert hh_parser.url == 'https://api.hh.ru/vacancies'
    assert hh_parser.headers == {'User-Agent': 'HH-User-Agent'}
    assert hh_parser.params == {'text': '', 'page': 0, 'per_page': 100}
    assert hh_parser.vacancies == []


@patch('src.external_api.requests.get')
def test_load_vacancies_returns_list(mock_get, hh_parser):
    mock_response = Mock()
    mock_response.json.return_value = {
        'items': [
            {
                'id': '1',
                'name': 'Python Developer',
                'alternate_url': 'https://hh.ru/vacancy/1',
                'salary': {'from': 100000, 'to': 150000, 'currency': 'RUR'},
                'snippet': {'requirement': 'Python experience'}
            }
        ]
    }
    mock_get.return_value = mock_response

    vacancies = hh_parser.load_vacancies('Python')

    assert isinstance(vacancies, list)
    assert len(vacancies) == 20


@patch('src.external_api.requests.get')
def test_load_vacancies_with_empty_response(mock_get, hh_parser):
    mock_response = Mock()
    mock_response.json.return_value = {'items': []}
    mock_get.return_value = mock_response

    vacancies = hh_parser.load_vacancies('NonexistentKeyword')

    assert len(vacancies) == 0
