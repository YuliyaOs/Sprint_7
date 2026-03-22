from api_framework.base_api import BaseApi
import configurations


class CourierApi(BaseApi):

    def create_courier(self, login, password, first_name):
        payload = {"login": login,
                   "password": password,
                   "firstName": first_name}
        response = self.post_request(
            configurations.CREATE_COURIER, data=payload)
        return response

    def login_courier(self, login, password):
        payload = {"login": login,
                   "password": password}
        response = self.post_request(
            configurations.LOGIN_COURIER, data=payload)
        return response

    def delete_courier(self, id):
        response = self.delete_request(
            configurations.CREATE_COURIER+f'/{id}')
        return response

    def accept_order(self, id, courier_id):
        response = self.put_request(
            configurations.ACCEPT_ORDER+f'{id}'+'?courierId='+f'{courier_id}')
        return response
