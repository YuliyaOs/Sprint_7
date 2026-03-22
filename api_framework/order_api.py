from api_framework.base_api import BaseApi
import configurations


class OrderApi(BaseApi):

    def create_order(self, data):
        response = self.post_request(
            configurations.CREATE_ORDER, json=data)
        return response

    def get_list_of_orders(self):
        response = self.get_request(
            configurations.GET_LIST_OF_ORDERS)
        return response

    def get_order_with_track(self, track):
        response = self.get_request(
            configurations.GET_ORDER_WITH_TRACK+'?t='+f'{track}')
        return response
