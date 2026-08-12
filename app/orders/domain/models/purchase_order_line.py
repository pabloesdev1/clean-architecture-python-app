from app.orders.domain.models.product import Product
from app.orders.domain.models.value_objects.quantity import Quantity
from app.orders.domain.models.common import AbstractModel
from app.orders.domain.exceptions.purchase_order_exceptions import InvalidPurchaseOrderLineError

class PurchaseOrderLine(AbstractModel):

    def __init__(
        self,
        product: Product,
        quantity: Quantity,
        unit_price: float,
        **kwargs
    ) -> None:
        super().__init__(**kwargs)
        
        if unit_price < 0:
            raise InvalidPurchaseOrderLineError("Unit price cannot be negative.")

        self.product = product
        self.quantity = quantity
        self.unit_price = unit_price

    @property
    def subtotal(self) -> float:
        return self.quantity.amount * self.unit_price
