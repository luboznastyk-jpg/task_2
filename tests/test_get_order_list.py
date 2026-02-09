import allure
from data import Msg, Ingredients
from methods import Methods

@allure.feature("Тест на получение списка заказов конкретного пользователя")
class TestGetOrderList:

    @allure.title('Тест получение списка заказов авторизованного пользователя')
    def test_orders_list_auth_user_success(self, user_data_creation_and_clean_up):
        Methods.create_order(user_data_creation_and_clean_up['access_token'], Ingredients.ingredients)
        order_response = Methods.get_order_list(user_data_creation_and_clean_up['access_token'])

        assert order_response.status_code == 200
        assert  "orders" in order_response.text

    @allure.title('Проверка получения заказов без авторизации')
    def test_get_order_list_without_auth(self):
        response = Methods.get_order_list(None)
        assert response.status_code == 401 and response.json()['message'] == Msg.UNAUTHORIZED_USER