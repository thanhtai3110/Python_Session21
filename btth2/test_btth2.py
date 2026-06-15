import pytest

from btth2 import (
    add_to_order,
    calculate_total,
    InvalidQuantityError,
    ItemNotFoundError
)


def test_calculate_total():
    """
    Test total calculation.
    """

    mock_order = [
        {
            "code": "P1",
            "quantity": 2
        },
        {
            "code": "F1",
            "quantity": 1
        }
    ]

    result = calculate_total(
        mock_order
    )

    assert result == 125000


def test_invalid_quantity():
    """
    Test negative quantity.
    """

    order = []

    with pytest.raises(
        InvalidQuantityError
    ):
        add_to_order(
            order,
            "P1",
            -1
        )


def test_invalid_drink_code():
    """
    Test invalid drink code.
    """

    order = []

    with pytest.raises(
        ItemNotFoundError
    ):
        add_to_order(
            order,
            "A1",
            1
        )