from api.api_manager import ApiManager


class TestMovieAPI:
    def test_get_all_movies(self, api_manager: ApiManager):
        """
        Тест на получение всех фильмов
        """
        response = api_manager.movie_api.get_all_movies(expected_status=200)
        response_data = response.json()

        assert response_data["pageSize"] == 10, "Pagination size is not 10"

    def test_create_movie(self, api_manager: ApiManager, login_admin, movie_data):
        """
        Тест создания фильма
        """
        response_data_movie = self._create_new_movie(api_manager, login_admin, movie_data)

        assert response_data_movie["name"] == movie_data["name"], "Names doesn't match"
        assert response_data_movie["price"] == movie_data["price"], "Prices doesn't match"

    def test_get_movie_by_id(self, api_manager: ApiManager, login_admin, movie_data):
        """
        Тест для получения фильма по ID
        :param api_mamager: менеджер для работы с API классами
        :param login_admin: креды админа
        :param movie_data: данные о фильме
        """
        response_data_movie = self._create_new_movie(api_manager, login_admin, movie_data)

        assert "id" in response_data_movie, "No ID in response"
        movie_id = response_data_movie["id"]

        movie_by_id = api_manager.movie_api.get_movie_info(movie_id, 200)
        movie_by_id_data = movie_by_id.json()

        assert movie_id == movie_by_id_data["id"], "IDs are not the same"
        assert movie_by_id_data["name"] == movie_data["name"], "Names doesn't match"

    def test_delete_movie(self, api_manager: ApiManager, login_admin, movie_data):
        response_data_movie = self._create_new_movie(api_manager, login_admin, movie_data)

        assert "id" in response_data_movie, "No ID in response"
        movie_id = response_data_movie["id"]

        response = api_manager.movie_api.delete_movie(movie_id, 200)
        assert movie_id == response.json().get("id"), "IDs are not the same"

    def test_update_movie(self, api_manager: ApiManager, login_admin, movie_data, update_data):
        response_data_movie = self._create_new_movie(api_manager, login_admin, movie_data)

        movie_id = response_data_movie["id"]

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

        response = api_manager.auth_api.login_admin(login_admin, 200)
        response_movie = api_manager.movie_api.create_movie(movie_data, 400)

    def test_get_movie_by_zero_id(self, api_manager: ApiManager):
        """
        Негативный тест поиска фильма с ID = 0
        """
        response = api_manager.movie_api.get_movie_info(0, 404)

    def test_unauthorized_delete(self, api_manager):
        """
        Негативный тест удаление фильма без авторизации
        """
        response = api_manager.movie_api.delete_movie(1, 401)

    def test_update_with_incorrect_data(self, api_manager, movie_data, login_admin):
        """
        Негативный тест передача неверных данных для обновления информации
        """
        response_data_movie = self._create_new_movie(api_manager, login_admin, movie_data)

        movie_id = response_data_movie["id"]
        new_movie_data = {
            "title": "new title",
            "duration": 100
        }
        response = api_manager.movie_api.update_movie(movie_id, new_movie_data, 404)





    def _create_new_movie(self, api_manager, login_admin, movie_data):
        response = api_manager.auth_api.login_admin(login_admin, 200)
        response_data = response.json()
        assert "accessToken" in response_data, "Token missing"
        response_movie = api_manager.movie_api.create_movie(movie_data)
        return response_movie.json()



