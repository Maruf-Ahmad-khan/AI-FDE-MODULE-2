from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, StrictInt


class Order(BaseModel):
    """Validated restaurant order model."""

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    customer_name: str = Field(
        min_length=2,
        max_length=100
    )

    quantity: StrictInt = Field(
        gt=0
    )

    price: float = Field(
        ge=0
    )

    special_instructions: str | None = None

    order_status: Literal[
        "pending",
        "confirmed",
        "preparing",
        "completed",
        "cancelled"
    ] = "pending"
