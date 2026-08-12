from enum import Enum
from app.orders.domain.models.common import AbstractModel
from app.orders.domain.models.purchase_order_line import PurchaseOrderLine
from app.orders.domain.exceptions.purchase_order_exceptions import (
    PurchaseOrderNotPendingError,
    EmptyPurchaseOrderError,
    InvalidPurchaseOrderStatusTransitionError
)


class PurchaseOrderStatus(Enum):
    PENDING = "pending"
    APPROVED = "approved"
    RECEIVED = "received"
    CANCELLED = "cancelled"


class PurchaseOrder(AbstractModel):
    def __init__(
        self,
        supplier_id: int,
        purchase_order_lines: list[PurchaseOrderLine] | None = None,
        status: PurchaseOrderStatus = PurchaseOrderStatus.PENDING,
        **kwargs,
    ) -> None:
        super().__init__(**kwargs)
        self.supplier_id = supplier_id
        self.purchase_order_lines = purchase_order_lines if purchase_order_lines is not None else []
        self.status = status

    def total(self) -> float:
        return sum(line.subtotal for line in self.purchase_order_lines)

    def add_line(self, line: PurchaseOrderLine) -> None:
        if self.status != PurchaseOrderStatus.PENDING:
            raise PurchaseOrderNotPendingError("Cannot modify a non-pending order.")
        self.purchase_order_lines.append(line)

    def receive(self) -> None:
        if self.status != PurchaseOrderStatus.APPROVED:
            raise InvalidPurchaseOrderStatusTransitionError("Order must be approved before receiving.")
        self.status = PurchaseOrderStatus.RECEIVED

    def approve(self) -> None:
        """ No se puede aprobar una orden sin items """
        if not self.purchase_order_lines:
            raise EmptyPurchaseOrderError("Cannot approve an order with no lines.")
        self.status = PurchaseOrderStatus.APPROVED

    def cancel(self) -> None:
        if self.status == PurchaseOrderStatus.RECEIVED:
            raise InvalidPurchaseOrderStatusTransitionError("Cannot cancel a received order.")
        self.status = PurchaseOrderStatus.CANCELLED
