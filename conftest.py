import pytest
from api_framework.courier_api import CourierApi
from api_framework.order_api import OrderApi
from helpers import generate_data
import data


@pytest.fixture
def data_of_courier():
    login = generate_data.generate_random_string(10)
    password = generate_data.generate_random_string(10)
    first_name = generate_data.generate_random_string(10)
    return login, password, first_name


@pytest.fixture
def data_for_create_courier_with_delete(data_of_courier):
    courier_api = CourierApi()
    yield {'courier_api': courier_api, 'data_of_courier': data_of_courier}
    courier_api.delete_courier(courier_api.login_courier(
        data_of_courier[0], data_of_courier[1]).json()['id'])


@pytest.fixture
def data_for_create_courier(data_of_courier):
    courier_api = CourierApi()
    return {'courier_api': courier_api, 'data_of_courier': data_of_courier}


@pytest.fixture
def data_for_login_courier_with_delete(data_of_courier):
    courier_api = CourierApi()
    courier_api.create_courier(*data_of_courier)
    yield {'courier_api': courier_api, 'data_of_courier': [data_of_courier[0], data_of_courier[1]]}
    courier_api.delete_courier(courier_api.login_courier(
        data_of_courier[0], data_of_courier[1]).json()['id'])


@pytest.fixture
def data_for_login_courier(data_of_courier):
    courier_api = CourierApi()
    courier_api.create_courier(*data_of_courier)
    return {'courier_api': courier_api, 'data_of_courier': [data_of_courier[0], data_of_courier[1]]}


@pytest.fixture
def data_for_order():
    order_api = OrderApi()
    order_body = data.order_body
    return {'order_api': order_api, 'order_body': order_body}


@pytest.fixture
def data_for_get_list_of_orders():
    return OrderApi()


@pytest.fixture
def data_for_get_order_with_track():
    order_api = OrderApi()
    track = order_api.create_order(data.order_body).json()['track']
    return {'order_api': order_api, 'track': track}


@pytest.fixture
def data_for_delete_courier(data_of_courier):
    courier_api = CourierApi()
    courier_api.create_courier(*data_of_courier)
    id = courier_api.login_courier(
        data_of_courier[0], data_of_courier[1]).json()['id']
    return {'courier_api': courier_api, 'id': id}


@pytest.fixture
def data_for_accept_order(data_of_courier):
    courier_api = CourierApi()
    order_api = OrderApi()
    courier_api.create_courier(*data_of_courier)
    courier_id = courier_api.login_courier(
        data_of_courier[0], data_of_courier[1]).json()['id']
    track = order_api.create_order(data.order_body).json()['track']
    id = order_api.get_order_with_track(track).json()['order']['id']
    yield {'courier_api': courier_api, 'courier_id': courier_id, 'id': id}
    courier_api.delete_courier(courier_api.login_courier(
        data_of_courier[0], data_of_courier[1]).json()['id'])
