import uuid
from pydantic import BaseModel
from app.orders.domain.models.user import User
from app.orders.domain.contracts.purchase_order_repository import PurchaseOrderRepository


class ReceivePurchaseOrderInput(BaseModel):
    purchase_order_id: uuid.UUID


class ReceivePurchaseOrderUseCase:
    
    def __init__(
        self,
        purchase_order_repository: PurchaseOrderRepository,
    ) -> None:
        self.purchase_order_repository = purchase_order_repository

    def execute(self, data: ReceivePurchaseOrderInput, current_user: User) -> uuid.UUID:
        order = self.purchase_order_repository.get_by_id(data.purchase_order_id)
        order.status = "RECEIVED"
        order.updated_by = current_user
        if order is None:
            raise ValueError("Purchase order not found.")
        self.purchase_order_repository.save(order)
        return data.purchase_order_id
