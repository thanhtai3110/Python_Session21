import logging

DRINK_MENU = {
    "P1": {
        "name": "Phin Sữa Đá",
        "price": 35000
    },
    "F1": {
        "name": "Freeze Trà Xanh",
        "price": 55000
    },
    "T1": {
        "name": "Trà Sen Vàng",
        "price": 45000
    }
}


class ItemNotFoundError(Exception):
    """Drink code not found."""


class InvalidQuantityError(Exception):
    """Invalid quantity."""


def add_to_order(current_order, drink_code, quantity):
    """
    Add drink to order.
    """

    drink_code = drink_code.strip().upper()

    if drink_code not in DRINK_MENU:
        raise ItemNotFoundError(drink_code)

    if quantity <= 0:
        raise InvalidQuantityError(quantity)

    current_order.append(
        {
            "code": drink_code,
            "quantity": quantity
        }
    )

    logging.info(
        "Added %s of %s to order",
        quantity,
        drink_code
    )


def calculate_total(current_order):
    """
    Calculate total amount.
    """

    total = 0

    for item in current_order:
        price = DRINK_MENU[
            item["code"]
        ]["price"]

        total += (
            price * item["quantity"]
        )

    return total