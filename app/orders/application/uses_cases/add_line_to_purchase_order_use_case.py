import uuid
from pydantic import BaseModel
from app.orders.domain.models.user import User
from app.orders.domain.models.purchase_order_line import PurchaseOrderLine
from app.orders.domain.models.value_objects.quantity import Quantity
from app.orders.domain.contracts.purchase_order_repository import PurchaseOrderRepository
from app.orders.domain.contracts.product_repository import ProductRepository


class AddLineToPurchaseOrderInput(BaseModel):
    purchase_order_id: uuid.UUID
    product_id: uuid.UUID
    quantity: int
    unit_price: float


class AddLineToPurchaseOrderOutput(BaseModel):
    id: uuid.UUID


class AddLineToPurchaseOrderUseCase:
    def __init__(
        self,
        purchase_order_repository: PurchaseOrderRepository,
        product_repository: ProductRepository,
    ) -> None:
        self.purchase_order_repository = purchase_order_repository
        self.product_repository = product_repository

    def execute(self, data: AddLineToPurchaseOrderInput, current_user: User) -> None:
        order = self.purchase_order_repository.get_by_id(data.purchase_order_id)
        if order is None:
            raise ValueError("Purchase order not found.")

        product = self.product_repository.get_by_id(data.product_id)
        if product is None:
            raise ValueError("Product not found.")

        line = PurchaseOrderLine(
            product=product,
            quantity=Quantity(amount=data.quantity),
            unit_price=data.unit_price,
        )

        order.add_line(line)
        self.purchase_order_repository.add_line(order.id, line)
