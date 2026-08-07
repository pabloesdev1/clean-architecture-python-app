import uuid
from abc import ABC, abstractmethod
from app.orders.domain.models.purchase_order import PurchaseOrder, PurchaseOrderLine


class PurchaseOrderRepository(ABC):

    @abstractmethod
    def get_by_id(self, order_id: uuid.UUID) -> PurchaseOrder | None: ...

    @abstractmethod
    def list(self) -> list[PurchaseOrder] | None: ...

    @abstractmethod
    def save(self, order: PurchaseOrder) -> uuid.UUID: ...

    @abstractmethod
    def add_line(self, order_id: uuid.UUID, line: PurchaseOrderLine) -> None: ...
