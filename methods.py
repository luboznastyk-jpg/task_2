import requests
import allure
from urls import Url

class Methods:
    @staticmethod
    @allure.step("Создание пользователя")
    def create_user(body):
        return requests.post(url=Url.CREATE_USER, json=body, verify=False)

    @staticmethod
    @allure.step("Авторизация пользователя")
    def login_user(body):
        return requests.post(url=Url.LOGIN_USER, json=body, verify=False)

    @staticmethod
    @allure.step("Получение нового токена")
    def get_user_token(email, password):
        response = requests.post(
            url=Url.LOGIN_USER,
            json={"email": email, "password": password}
            , verify=False)
        if response.status_code == 200:
            return response.json().get("refreshToken")
        return None

    @staticmethod
    @allure.step("Выход пользователя")
    def logout_user(token):
        headers = {"token": f"{token}"}
        return requests.post(url=Url.LOGOUT_USER, headers=headers)

    @staticmethod
    @allure.step("Создание заказа")
    def create_order(token: str | None, body: dict) -> requests.Response:
       headers = {}
       if token:
          headers["Authorization"] = token
       return requests.post(url=Url.CREATE_ORDER, headers=headers, json=body, verify=False)

    @staticmethod
    @allure.step("Получение списка заказов")
    def get_order_list(token: str | None) -> requests.Response:
        headers = {}
        if token:
            headers["Authorization"] = token
        return requests.get(url=Url.CREATE_ORDER, headers=headers, verify=False)
