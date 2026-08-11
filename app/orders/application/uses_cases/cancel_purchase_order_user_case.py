import uuid
from pydantic import BaseModel
from app.orders.domain.models.user import User
from app.orders.domain.contracts.purchase_order_repository import PurchaseOrderRepository


class CancelPurchaseOrderInput(BaseModel):
    purchase_order_id: uuid.UUID


class CancelPurchaseOrderUseCase:

    def __init__(self, repository: PurchaseOrderRepository) -> None:
            self.purchase_order_repository = repository

    def execute(self, data: CancelPurchaseOrderInput, current_user: User) -> None:
        order = self.purchase_order_repository.get_by_id(data.purchase_order_id)
        order.status = "CANCELLED"
        order.updated_by = current_user
        if order is None:
            raise ValueError("Purchase order not found.")
        self.purchase_order_repository.save(order)
        return data.purchase_order_id
