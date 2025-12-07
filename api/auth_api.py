from constants import AUTH_URL, AUTH_ENDPOINT
from custom_requester.custom_requester import CustomRequester


class AuthAPI(CustomRequester):
    """
    Класс для авторизации пользователя
    """
    def __init__(self, session):
        super().__init__(session=session, base_url=AUTH_URL)
        self.session=session


    def login_admin (self, login_data, expected_status=201):
        """
        Авторизация пользователя.
        :param: login_data: данные для входа
        :param expected_status: Ожидаемый статус-код.
        :return: JWT токен.
        """
        response = self.send_request(
            method="POST",
            endpoint=AUTH_ENDPOINT,
            data=login_data,
            expected_status=expected_status
        )

        token = response.json().get("accessToken")
        if token:
            self.set_auth_token(token)

        return response

    def authenticate(self, admin_creds):
        login_data = {
            "email": admin_creds[0],
            "password": admin_creds[1]
        }

        response = self.login_admin(login_data).json()
        if "accessToken" not in response:
            raise KeyError("token is missing")

        token = response["accessToken"]
        self._update_session_headers(**{"authorization": "Bearer " + token})