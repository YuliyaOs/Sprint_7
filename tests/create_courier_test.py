import data
import allure


class TestCreateCourier:

    @allure.title('Создание курьера')
    def test_successful_create_courier(self, data_for_create_courier_with_delete):
        response = data_for_create_courier_with_delete['courier_api'].create_courier(
            *data_for_create_courier_with_delete['data_of_courier'])
        assert response.status_code == 201 and response.json(
        ) == data.create_courier_response[201]

    @allure.title('Создание курьера (без firstName)')
    def test_successful_create_courier_without_firstName(self, data_for_create_courier_with_delete):
        login, password, first_name = data_for_create_courier_with_delete['data_of_courier']
        first_name = None
        response = data_for_create_courier_with_delete['courier_api'].create_courier(
            *data_for_create_courier_with_delete['data_of_courier'])
        assert response.status_code == 201 and response.json(
        ) == data.create_courier_response[201]

    @allure.title('Создание двух одинаковых курьеров')
    def test_unsuccessful_create_two_identical_couriers(self, data_for_create_courier):
        response_1 = data_for_create_courier['courier_api'].create_courier(
            *data_for_create_courier['data_of_courier'])
        response_2 = data_for_create_courier['courier_api'].create_courier(
            *data_for_create_courier['data_of_courier'])
        assert response_2.status_code == 409 and response_2.json()[
            'message'] == data.create_courier_response[409]

    @allure.title('Создание курьера с существующим логином')
    def test_unsuccessful_create_courier_with_existing_login(self, data_for_create_courier, data_of_courier):
        login, password, first_name = data_for_create_courier['data_of_courier']
        response_1 = data_for_create_courier['courier_api'].create_courier(
            login, password, first_name)
        password, first_name = data_of_courier[1], data_of_courier[2]
        response_2 = data_for_create_courier['courier_api'].create_courier(
            login, password, first_name)
        assert response_2.status_code == 409 and response_2.json()[
            'message'] == data.create_courier_response[409]

    @allure.title('Создание курьера без логина')
    def test_unsuccessful_create_courier_without_login(self, data_for_create_courier):
        login, password, first_name = data_for_create_courier['data_of_courier']
        login = None
        response = data_for_create_courier['courier_api'].create_courier(
            login, password, first_name)
        assert response.status_code == 400 and response.json()[
            "message"] == data.create_courier_response[400]

    @allure.title('Создание курьера без пароля')
    def test_unsuccessful_create_courier_without_password(self, data_for_create_courier):
        login, password, first_name = data_for_create_courier['data_of_courier']
        password = None
        response = data_for_create_courier['courier_api'].create_courier(
            login, password, first_name)
        assert response.status_code == 400 and response.json()[
            "message"] == data.create_courier_response[400]
