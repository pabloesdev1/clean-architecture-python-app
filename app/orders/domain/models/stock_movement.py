from enum import Enum
from app.orders.domain.models.common import AbstractModel
from app.orders.domain.models.product import Product
from app.orders.domain.models.value_objects.quantity import Quantity


class StockMovementType(Enum):
    RESTOCK = "restock"


class StockMovement(AbstractModel):
    def __init__(
        self,
        product: Product,
        quantity: Quantity,
        movement_type: StockMovementType = StockMovementType.RESTOCK,
        **kwargs
    ) -> None:
        super().__init__(**kwargs)
        self.product = product
        self.quantity = quantity
        self.movement_type = movement_type
