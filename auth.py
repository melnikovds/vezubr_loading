import requests

class AuthHelper:
    BASE_URL = "https://api.vezubr.com"
    LOGIN_ENDPOINT = "/v1/api/user/login"

    USERS = {
        "client": {
            "username": "coppernaval@somoj.com",
            "password": "/4lken&_K`"
        },
        "expeditor": {
            "username": "magentadael@somoj.com",
            "password": "qmf=8E5S8("
        },
        "contractor": {
            "username": "realistic3816@somoj.com",
            "password": "3>fDSBVakL"
        }
    }

    @classmethod
    def login_as(cls, role: str) -> str:
        """
        авторизуется под заданной ролью и возвращает строку с токеном.
        """
        if role not in cls.USERS:
            raise ValueError(f"Неизвестная роль: {role}")

        credentials = cls.USERS[role]
        url = cls.BASE_URL + cls.LOGIN_ENDPOINT
        response = requests.post(url, json=credentials)

        if response.status_code != 200:
            raise Exception(f"Ошибка авторизации для роли '{role}': {response.status_code} - {response.text}")

        token = response.json().get("token")
        if not token:
            raise Exception(f"Не удалось получить токен для роли '{role}'")

        return token

# class AuthHelper:
#     BASE_URL = "https://api.vezubr.com"
#     LOGIN_ENDPOINT = "/v1/api/user/login"
#
#     USERS = {
#         "client": {
#             "username": "coppernaval@somoj.com",
#             "password": "/4lken&_K`"
#         },
#         "expeditor": {
#             "username": "magentadael@somoj.com",
#             "password": "qmf=8E5S8("
#         },
#         "contractor": {
#             "username": "realistic3816@somoj.com",
#             "password": "3>fDSBVakL"
#         }
#     }
#
#     @classmethod
#     def login_as(cls, role: str) -> str:
#         """
#         Авторизуется под заданной ролью и возвращает строку с токеном.
#         """
#         if role not in cls.USERS:
#             raise ValueError(f"Неизвестная роль: {role}")
#
#         credentials = cls.USERS[role]
#         url = cls.BASE_URL + cls.LOGIN_ENDPOINT
#
#         print(f"Sending request to {url} with credentials: {credentials}")  # Отладочный вывод
#         response = requests.post(url, json=credentials)
#         print(f"Response status code: {response.status_code}, body: {response.text}")  # Отладочный вывод
#
#         if response.status_code != 200:
#             raise Exception(f"Ошибка авторизации для роли '{role}': {response.status_code} - {response.text}")
#
#         token = response.json().get("token")
#         if not token:
#             raise Exception(f"Не удалось получить токен для роли '{role}'")
#
#         return token







