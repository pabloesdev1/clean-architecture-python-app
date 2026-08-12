import uuid
from app.orders.domain.contracts.purchase_order_repository import PurchaseOrderRepository


class FakePurchaseOrderRepository(PurchaseOrderRepository):

    def __init__(self) -> None:
        self._orders: dict[uuid.UUID, any] = {}

    def get_by_id(self, order_id: uuid.UUID):
        return self._orders.get(order_id)

    def save(self, order) -> None:
        self._orders[order.id] = order

    def list(self):
        return super().list()

    def add_line(self, order_id, line):
        return super().add_line(order_id, line)