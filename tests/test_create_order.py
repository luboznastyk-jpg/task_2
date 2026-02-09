import allure
from data import Msg, Ingredients
from helpers import Generator
from methods import Methods

@allure.feature("Тесты на создание заказа")
class TestCreateOrder:

    @allure.title("Тест создания заказа после авторизации и выбора ингредиентов")
    def test_create_order_success(self, user_data_creation_and_clean_up):
        user_body = user_data_creation_and_clean_up
        Methods.login_user(body=user_body)
        order_body = Ingredients.ingredients
        response = Methods.create_order(user_data_creation_and_clean_up['access_token'], body=order_body)

        assert response.status_code == 200
        assert response.json().get("success") is True


    @allure.title("Тест создание заказа неавторизованным пользователем")
    def test_create_order_unauthorized_user(self):
        order_body = Ingredients.ingredients
        response = Methods.create_order(None, body=order_body)
        assert response.status_code == 200
        assert response.json()['success'] is True

    @allure.title("Тест создание заказа с несуществующим ингредиентом")
    def test_create_order_random_invalid_ingredient(self, user_data_creation_and_clean_up):
        order_body = {"ingredients": [Generator.random_invalid_id()]}
        response = Methods.create_order(user_data_creation_and_clean_up['access_token'], body=order_body)
        assert response.status_code == 500

    @allure.title("Тест создание заказа без ингредиентов")
    def test_create_order_without_ingredient(self, user_data_creation_and_clean_up):
        order_body = {"ingredients": []}
        response = Methods.create_order(user_data_creation_and_clean_up['access_token'], body=order_body)
        assert response.status_code == 400
        assert response.json().get("message") == Msg.CREATE_ORDER_INVALID_INGREDIENTS