import pytest
import allure


class TestCreateOrder:

    @allure.title('Создание заказа')
    @pytest.mark.parametrize('color', [['BLACK'], ['GREY'], ['BLACK', 'GREY'], []])
    def test_succesful_create_order(self, color, data_for_order):
        order_body = data_for_order['order_body']
        order_body['color'] = color
        response = data_for_order['order_api'].create_order(order_body)
        assert response.status_code == 201 and "track" in response.json()
