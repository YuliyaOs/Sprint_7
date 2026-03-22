import data
import allure


class TestGetOrderWith_track:

    @allure.title('Получение заказа по номеру')
    def test_succesful_get_order_with_track(self, data_for_get_order_with_track):
        response = data_for_get_order_with_track['order_api'].get_order_with_track(
            data_for_get_order_with_track['track'])
        assert response.status_code == 200 and 'order' in response.json()

    @allure.title('Получение заказа без номера')
    def test_unsuccesful_get_order_without_track(self, data_for_get_order_with_track):
        track = ''
        response = data_for_get_order_with_track['order_api'].get_order_with_track(
            track)
        assert response.status_code == 400 and response.json(
        )['message'] == data.get_order_with_track[400]

    @allure.title('Получение заказа по несуществующему номеру')
    def test_unsuccesful_get_order_with_uncorrect_track(self, data_for_get_order_with_track):
        track = '45'
        response = data_for_get_order_with_track['order_api'].get_order_with_track(
            track)
        assert response.status_code == 404 and response.json(
        )['message'] == data.get_order_with_track[404]
