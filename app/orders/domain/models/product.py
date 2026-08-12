from app.orders.domain.models.common import AbstractModel
from app.orders.domain.exceptions.product_exceptions import InvalidProductDataError

class Product(AbstractModel):
    def __init__(
        self,
        name: str,
        price: float,
        description: str,
        category: str,
        reorder_level: int,
        available_quantity: int,
        reserved_quantity: int,
        **kwargs
    ) -> None:
        super().__init__(**kwargs)

        if not name.strip():
            raise InvalidProductDataError("Product name cannot be empty.")

        if available_quantity < 0:
            raise InvalidProductDataError("Available quantity cannot be negative.")

        if reserved_quantity < 0:
            raise InvalidProductDataError("Reserved quantity cannot be negative.")

        if price < 0:
            raise InvalidProductDataError("Price cannot be negative.")

        self.name = name
        self.price = price
        self.description = description
        self.category = category
        self.reorder_level = reorder_level
        self.available_quantity = available_quantity
        self.reserved_quantity = reserved_quantity

    def needs_reorder(self) -> bool:
        return self.available_quantity <= self.reorder_level

    def total_quantity(self) -> int:
        return self.available_quantity + self.reserved_quantity
