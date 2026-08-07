from app.orders.domain.models.purchase_order import PurchaseOrder
from app.orders.domain.models.stock_movement import StockMovement, StockMovementType


class PurchaseOrderReceptionService:

    def receive(self, order: PurchaseOrder) -> list[StockMovement]:
        order.receive()
        movements = []
        for line in order.purchase_order_lines:
            line.product.available_quantity += line.quantity.amount
            movements.append(StockMovement(
                product=line.product,
                quantity=line.quantity,
                movement_type=StockMovementType.RESTOCK,
            ))
        return movements
