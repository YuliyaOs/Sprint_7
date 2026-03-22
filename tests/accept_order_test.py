import data
import allure


class TestAcceptOrder:

    @allure.title('Принятие заказа')
    def test_succesful_accept_order(self, data_for_accept_order):
        response = data_for_accept_order['courier_api'].accept_order(
            data_for_accept_order['id'], data_for_accept_order['courier_id'])
        assert response.status_code == 200 and response.json(
        ) == data.accept_order_response[200]

    @allure.title('Принятие заказа с неверным id заказа')
    def test_unsuccesful_accept_order_with_uncorrect_id_order(self, data_for_accept_order):
        id = '999'
        response = data_for_accept_order['courier_api'].accept_order(
            id, data_for_accept_order['courier_id'])
        assert response.status_code == 404 and response.json(
        )['message'] == data.accept_order_response['404/1']

    @allure.title('Принятие заказа с неверным id курьера')
    def test_unsuccesful_accept_order_with_uncorrect_id_courier(self, data_for_accept_order):
        courier_id = '999'
        response = data_for_accept_order['courier_api'].accept_order(
            data_for_accept_order['id'], courier_id)
        assert response.status_code == 404 and response.json(
        )['message'] == data.accept_order_response['404/2']

    @allure.title('Принятие заказа без id заказа')
    def test_unsuccesful_accept_order_without_id_order(self, data_for_accept_order):
        id = ''
        response = data_for_accept_order['courier_api'].accept_order(
            id, data_for_accept_order['courier_id'])
        assert response.status_code == 404 and response.json(
        )['message'] == data.accept_order_response['404']

    @allure.title('Принятие заказа без id курьера')
    def test_unsuccesful_accept_order_without_id_courier(self, data_for_accept_order):
        courier_id = ''
        response = data_for_accept_order['courier_api'].accept_order(
            data_for_accept_order['id'], courier_id)
        assert response.json(
        )['message'] == data.accept_order_response[400]
        assert response.status_code == 400
