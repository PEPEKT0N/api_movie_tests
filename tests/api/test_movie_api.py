from api.api_manager import ApiManager


class TestMovieAPI:
    def test_get_all_movies(self, api_manager: ApiManager):
        """
        Тест на получение всех фильмов
        """
        response = api_manager.movie_api.get_all_movies(expected_status=200)
        response_data = response.json()

        assert response_data["pageSize"] == 10, "Pagination size is not 10"

    def test_create_movie(self, create_movie, movie_data):
        """
        Тест создания фильма
        """
        assert create_movie["name"] == movie_data["name"], "Names doesn't match"
        assert create_movie["price"] == movie_data["price"], "Prices doesn't match"
        assert create_movie["description"] == movie_data["description"], "Descriptions doesn't match"
        assert create_movie["location"] == movie_data["location"], "Locations doesnt' match"
        assert create_movie["genreId"] == movie_data["genreId"], "Genres doesn't match"

    def test_get_movie_by_id(self, api_manager: ApiManager, create_movie):
        """
        Тест для получения фильма по ID
        :param api_mamager: менеджер для работы с API классами
        :param login_admin: креды админа
        :param movie_data: данные о фильме
        """
        movie_id = create_movie["id"]

        response = api_manager.movie_api.get_movie_info(movie_id, 200)
        data = response.json()
        assert data["id"] == movie_id
        assert data["name"] == create_movie["name"]

    def test_delete_movie(self, api_manager: ApiManager, create_movie):
        movie_id = create_movie["id"]
        api_manager.movie_api.delete_movie(movie_id, 200)
        api_manager.movie_api.get_movie_info(movie_id, 404)


    def test_update_movie(self, api_manager: ApiManager, create_movie, update_data):
        movie_id = create_movie["id"]
        response = api_manager.movie_api.update_movie(movie_id, update_data, 200)
        response_data = response.json()

        assert response_data["name"] == update_data["name"], "Names doesn't match"
        assert response_data["description"] == update_data["description"], "Descriptions doesn't match"
        assert response_data["price"] == update_data["price"], "Prices doesn't match"

    def test_get_all_movie_with_negative_pagination_size(self, api_manager: ApiManager):
        """
        Негативный тест на получение всех фильмов с отрицательным размером пагинации
        """
        payload = {"pageSize": 0}
        response = api_manager.movie_api.get_all_movies(params=payload, expected_status=400)

    def test_create_movie_with_incorrect_location(self, api_manager, login_admin, movie_data):
        """
        Негативный тест создания фильма с некорректной локацией
        """
        movie_data["location"] = "NY"

        api_manager.auth_api.login(login_admin, 200)
        api_manager.movie_api.create_movie(movie_data, 401)

    def test_get_movie_by_zero_id(self, api_manager: ApiManager):
        """
        Негативный тест поиска фильма с ID = 0
        """
        api_manager.movie_api.get_movie_info(0, 404)

    def test_unauthorized_delete(self, api_manager):
        """
        Негативный тест удаление фильма без авторизации
        """
        api_manager.movie_api.delete_movie(1, 401)

    def test_update_with_incorrect_data(self, api_manager, create_movie):
        """
        Негативный тест передача неверных данных для обновления информации
        """
        movie_id = create_movie["id"]
        new_movie_data = {
            "title": "new title",
            "duration": 100
        }
        response = api_manager.movie_api.update_movie(movie_id, new_movie_data, 404)

    def _create_new_movie(self, api_manager, login_admin, movie_data):
        response = api_manager.auth_api.login(login_admin, 200)
        response_data = response.json()
        assert "accessToken" in response_data, "Token missing"
        response_movie = api_manager.movie_api.create_movie(movie_data)
        return response_movie.json()



