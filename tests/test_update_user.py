import requests
import pytest
import allure
from data import Msg
from urls import Url
from helpers import Generator
from methods import Methods


class TestUpdateUser:
    @allure.title('Проверка обновления данных авторизованного пользователя')
    def test_update_user_data_success(self):

        user_body = Generator.user_data()
        response = Methods.create_user(body=user_body)
        token = response.json()['accessToken']
        user_body = Generator.user_data()
        update_response =  requests.patch(url = Url.GET_USER_INFO,
                       json=user_body,
                       headers={'Authorization': token},
                       verify=False)

        assert update_response.status_code == 200
        assert update_response.json()['success'] == True


    @allure.title('Проверка обновления данных пользователя без авторизации')
    def test_update_user_data_without_auth_failed(self, user_data_creation_and_clean_up):
        user_body = user_data_creation_and_clean_up
        user_body['name'] = Generator.name()

        update_response = requests.patch(url = Url.GET_USER_INFO,
                                             data = user_body,
                                             verify=False)

        assert update_response.status_code == 401
        assert update_response.json()['message'] == Msg.UNAUTHORIZED_USER