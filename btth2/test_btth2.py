import pytest

from pos_logic import (
    add_to_order,
    calculate_total,
    InvalidQuantityError
)


def test_calculate_total():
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
    order = []

    with pytest.raises(
        InvalidQuantityError
    ):
        add_to_order(
            order,
            "P1",
            -1
        )