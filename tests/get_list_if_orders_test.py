import allure


class TestGetListOfOrders:

    @allure.title('Получение списка заказов')
    def test_succesful_get_list_of_orders(self, data_for_get_list_of_orders):
        response = data_for_get_list_of_orders.get_list_of_orders()
        assert response.status_code == 200 and 'orders' in response.json()
