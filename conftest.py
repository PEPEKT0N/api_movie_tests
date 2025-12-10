import pytest
import requests
from api.auth_api import AuthAPI
from api.api_manager import ApiManager
from utils.data_generator import DataGenerator

@pytest.fixture(scope="session")
def login_admin():
    return {
        "email": "api1@gmail.com",
        "password": "asdqwe123Q"
    }

@pytest.fixture(scope="function")
def session():
    """
    Фикстура для создания HTTP-сессии.
    """
    http_session = requests.Session()
    yield http_session
    http_session.close()

@pytest.fixture(scope="function")
def api_manager(session):
    """
    Фикстура для создания экземпляра ApiManager.
    """
    return ApiManager(session)

@pytest.fixture(scope="function")
def movie_data():
    """
    Фикстура для создания фильма
    """
    movie_title = DataGenerator.generate_random_movie_title()
    imageUrl = "https://image.url"
    price = DataGenerator.generate_random_int(100, 1001)
    description = DataGenerator.generate_random_str(30)
    location = DataGenerator.generate_random_location()
    published = True
    genreId = 1

    return {
        "name": movie_title,
        "imageUrl": imageUrl,
        "price": price,
        "description": description,
        "location": location,
        "published": published,
        "genreId": genreId
    }

@pytest.fixture(scope="function")
def update_data():
    """Данные для обновления фильма"""
    return {
        "name": DataGenerator.generate_random_movie_title(),
        "description": DataGenerator.generate_random_str(50),
        "price": DataGenerator.generate_random_int(500, 2000)
    }

@pytest.fixture(scope="function")
def authenticate_admin(api_manager, login_admin):
    """
    Авторизация админа. Обновляет session.headers токеном.
    """
    api_manager.auth_api.authenticate([login_admin["email"], login_admin["password"]])
    return api_manager


@pytest.fixture(scope="function")
def create_movie(api_manager, authenticate_admin, movie_data):
    """
    Создает фильм перед тестом.
    После теста — удаляет его.
    """
    response = api_manager.movie_api.create_movie(movie_data, expected_status=201)
    movie = response.json()
    movie_id = movie["id"]
    yield movie
    try:
        api_manager.movie_api.delete_movie(movie_id, expected_status=200)
    except:
        pass
