import data
import allure


class TestLoginCourier:

    @allure.title('Авторизация курьера')
    def test_succesful_login_courier(self, data_for_login_courier_with_delete):
        login, password = data_for_login_courier_with_delete['data_of_courier']
        response = data_for_login_courier_with_delete['courier_api'].login_courier(
            login, password)
        assert response.status_code == 200 and 'id' in response.json() and response.json()[
            'id'] is not None

    @allure.title('Авторизация курьера с неверным логином')
    def test_unsuccesful_login_courier_with_wrong_login(self, data_for_login_courier):
        login, password = data_for_login_courier['data_of_courier']
        login += '123'
        response = data_for_login_courier['courier_api'].login_courier(
            login, password)
        assert response.status_code == 404 and response.json(
        )['message'] == data.login_courier_response[404]

    @allure.title('Авторизация курьера с неверным паролем')
    def test_unsuccesful_login_courier_with_wrong_password(self, data_for_login_courier):
        login, password = data_for_login_courier['data_of_courier']
        password += '123'
        response = data_for_login_courier['courier_api'].login_courier(
            login, password)
        assert response.status_code == 404 and response.json(
        )['message'] == data.login_courier_response[404]

    @allure.title('Авторизация курьера без логина')
    def test_unsuccesful_login_courier_without_login(self, data_for_login_courier):
        login, password = data_for_login_courier['data_of_courier']
        login = ''
        response = data_for_login_courier['courier_api'].login_courier(
            login, password)
        assert response.status_code == 400 and response.json(
        )['message'] == data.login_courier_response[400]

    @allure.title('Авторизация курьера без пароля')
    def test_unsuccesful_login_courier_without_password(self, data_for_login_courier):
        login, password = data_for_login_courier['data_of_courier']
        password = ''
        response = data_for_login_courier['courier_api'].login_courier(
            login, password)
        assert response.json(
        )['message'] == data.login_courier_response[400]
        assert response.status_code == 400 and response.json(
        )['message'] == data.login_courier_response[400]
