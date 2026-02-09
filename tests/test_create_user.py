import allure
import requests
from methods import Methods
from helpers import Generator
from urls import Url
from data import Msg


class TestCreateUser:

    @allure.title("Тест на создание нового пользователя")
    def test_create_user_successful(self):
        user_body = Generator.user_data()
        response = Methods.create_user(body=user_body)
        token = response.json()['accessToken']

        assert response.status_code == 200
        assert response.json().get("success") is True
        requests.delete(Url.GET_USER_INFO, headers={'Authorization': token}, verify=False)

    @allure.title("Тест на создание пользователя с существующими данными")
    def test_create_user_twice_forbidden(self, user_data_creation_and_clean_up):
        user_body = user_data_creation_and_clean_up
        response = Methods.create_user(body=user_body)

        assert response.status_code == 403
        assert response.json().get("message") == Msg.USER_ALREADY_EXIST

    @allure.title("Тест на создание пользователя без обязательного атрибута")
    def test_create_user_without_required_attribute(self):
        incomplete_user_data = Generator.generate_invalid_body()
        response = Methods.create_user(body=incomplete_user_data)
        assert response.status_code == 403
        assert response.json().get("message") == Msg.CREATE_USER_NO_DATA
