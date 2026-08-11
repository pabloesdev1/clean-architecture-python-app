import uuid
from pydantic import BaseModel
from app.orders.domain.models.user import User
from app.orders.domain.models.purchase_order import PurchaseOrder
from app.orders.domain.contracts.purchase_order_repository import PurchaseOrderRepository


class CreatePurchaseOrderInput(BaseModel):
    supplier_id: int


class CreatePurchaseOrderOutput(BaseModel):
    id: uuid.UUID


class CreatePurchaseOrderUseCase:

    def __init__(
        self,
        repository: PurchaseOrderRepository
    ):
        self.repository = repository

    def execute(self, data: CreatePurchaseOrderInput, current_user: User) -> CreatePurchaseOrderOutput:
        order = PurchaseOrder(supplier_id=data.supplier_id)
        order.created_by = current_user
        order_id = self.repository.save(order)
        return CreatePurchaseOrderOutput(id=order_id)
