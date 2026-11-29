import pytest

from pydantic import ValidationError
from pydantic_practice.models import Order


def test_valid_order():

    order = Order(
        customer_name="Maruf",
        quantity=2,
        price=150
    )

    assert order.customer_name == "Maruf"
    assert order.quantity == 2
    assert order.order_status == "pending"


def test_negative_quantity_is_rejected():

    with pytest.raises(ValidationError):

        Order(
            customer_name="Maruf",
            quantity=-2,
            price=150
        )


def test_zero_price_is_allowed():

    order = Order(
        customer_name="Maruf",
        quantity=1,
        price=0
    )

    assert order.price == 0


def test_string_quantity_is_rejected():

    with pytest.raises(ValidationError):

        Order(
            customer_name="Maruf",
            quantity="2",
            price=150
        )
