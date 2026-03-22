
order_body = {
    "firstName": "elena",
    "lastName": "ivanova",
    "address": "lenina, 142 apt.",
    "metroStation": 55,
    "phone": "+7 800 355 35 35",
    "rentTime": 1,
    "deliveryDate": "2025-03-25",
    "comment": "qwerty",
    "color": [
        "BLACK"
    ]
}


create_courier_response = {201: {"ok": True},
                           409: "Этот логин уже используется. Попробуйте другой.",
                           400: "Недостаточно данных для создания учетной записи"}

delete_courier_response = {200: {"ok": True},
                           404: {"message":  "Недостаточно данных для удаления курьера"},
                           '404/2': {"message": "Курьера с таким id нет"}
                           }

login_courier_response = {400: "Недостаточно данных для входа",
                          404: "Учетная запись не найдена"}

accept_order_response = {200: {"ok": True},
                         400: "Недостаточно данных для поиска",
                         '404/1': "Заказа с таким id не существует",
                         '404/2': "Курьера с таким id не существует",
                         '404': "Not Found."}

get_order_with_track = {400: "Недостаточно данных для поиска",
                        404: "Заказ не найден"}
