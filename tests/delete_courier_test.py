import data
import allure


class TestDeleteCourier:

    @allure.title('Удаление курьера')
    def test_succesful_delete_courier(self, data_for_delete_courier):
        response = data_for_delete_courier['courier_api'].delete_courier(
            data_for_delete_courier['id'])
        assert response.status_code == 200 and response.json(
        ) == data.delete_courier_response[200]

    @allure.title('Удаление курьера без id')
    def test_unsuccesful_delete_courier_without_id(self, data_for_delete_courier):
        response = data_for_delete_courier['courier_api'].delete_courier('')
        assert response.status_code == 404 and data.delete_courier_response[404]

    @allure.title('Удаление курьера с несуществующим id')
    def test_unsuccesful_delete_courier_with_uncorrect_id(self, data_for_delete_courier):
        response = data_for_delete_courier['courier_api'].delete_courier(777)
        assert response.status_code == 404 and data.delete_courier_response['404/2']
