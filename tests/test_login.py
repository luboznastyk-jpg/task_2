import allure
from methods import Methods
from data import Msg
from helpers import Generator

class TestUserLogin:
    @allure.title("Тест авторизации под существующим пользователем")
    def test_existing_user_login(self, user_data_creation_and_clean_up):
        user_body = user_data_creation_and_clean_up
        response = Methods.login_user(body=user_body)
        assert response.status_code == 200
        assert response.json().get("success") is True

    @allure.title("Тест для авторизация с неверным паролем")
    def test_user_login_with_incorrect_password(self, user_data_creation_and_clean_up):
        user_body = user_data_creation_and_clean_up
        password = Generator.password()
        user_body['password'] = password
        response = Methods.login_user(body=user_body)
        assert response.status_code == 401
        assert response.json().get("message") == Msg.LOGIN_USER_INCORRECT_DATA

    @allure.title("Тест для авторизация с неверным email")
    def test_user_login_with_incorrect_email(self, user_data_creation_and_clean_up):
        user_body = user_data_creation_and_clean_up
        email = Generator.email()
        response = Methods.login_user(body={"email": email, "password": user_body["password"] })
        assert response.status_code == 401
        assert response.json().get("message") == Msg.LOGIN_USER_INCORRECT_DATA