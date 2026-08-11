import uuid
from pydantic import BaseModel
from app.orders.domain.models.user import User
from app.orders.domain.contracts.purchase_order_repository import PurchaseOrderRepository


class ListPurchaseOrdersOutput(BaseModel):
    id: uuid.UUID
    status: str
    supplier_id: int


class ListPurchaseOrdersUseCase:

    def __init__(
        self,
        repository: PurchaseOrderRepository
    ):
        self.repository = repository

    def execute(self, current_user: User) -> list[ListPurchaseOrdersOutput]:
        return [
            ListPurchaseOrdersOutput(
                id=item.id,
                status=item.status.value,
                supplier_id=item.supplier_id,
            )
            for item in self.repository.list()
        ]
            
