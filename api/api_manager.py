from api.auth_api import AuthAPI
from api.movie_api import MovieAPI

class ApiManager:
    """
    Класс для управления API-классами с единой HTTP-сессией
    """

    def __init__(self, session):
        """
        Иницифализация ApiManager
        :param session: HTTP-сессия, используемая всеми API-классами
        """
        self.session = session
        self.auth_api = AuthAPI(session)
        self.movie_api = MovieAPI(session)