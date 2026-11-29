from pydantic_practice.models import Order


def create_sample_order() -> Order:
    """Create a valid sample restaurant order."""

    return Order(
        customer_name="Maruf",
        quantity=2,
        price=150,
        special_instructions="No onions"
    )


def display_order(order: Order) -> None:
    """Display validated order information."""

    print("\nORDER CREATED SUCCESSFULLY")
    print("=" * 35)

    print("Customer:", order.customer_name)
    print("Quantity:", order.quantity)
    print("Price:", order.price)
    print("Instructions:", order.special_instructions)
    print("Status:", order.order_status)

    print("\nComplete Order Data:")
    print(order.model_dump())


def main() -> None:
    order = create_sample_order()
    display_order(order)


if __name__ == "__main__":
    main()
