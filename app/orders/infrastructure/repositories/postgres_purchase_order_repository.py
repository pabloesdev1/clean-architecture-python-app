import uuid
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.orders.domain.contracts.purchase_order_repository import PurchaseOrderRepository
from app.orders.domain.models.purchase_order import PurchaseOrder
from app.orders.domain.models.purchase_order_line import PurchaseOrderLine
from app.orders.infrastructure.models.purchase_order import PurchaseOrder as PurchaseOrderModel
from app.orders.infrastructure.models.purchase_order_lines import PurchaseOrderLine as PurchaseOrderLineModel
from app.orders.infrastructure.mappers.mappers import purchase_order_to_model, line_to_model, purchase_order_to_domain

class PostgresPurchaseOrderRepository(PurchaseOrderRepository):

    def __init__(self, session: Session) -> None:
        self.session = session

    def get_by_id(self, order_id: uuid.UUID) -> PurchaseOrder | None:
        model = self.session.get(PurchaseOrderModel, order_id)
        if model is None:
            return None
        return purchase_order_to_domain(model)

    def save(self, order: PurchaseOrder) -> uuid.UUID:
        model = self.session.get(PurchaseOrderModel, order.id)
        if model is None:
            model = purchase_order_to_model(order)
            self.session.add(model)
        else:
            model.status = order.status
            model.updated_by_id = order.updated_by.id
        self.session.commit()
        self.session.refresh(model)
        return model.id

    def add_line(self, order_id: uuid.UUID, line: PurchaseOrderLine) -> None:
        line_model = line_to_model(line, order_id)
        self.session.add(line_model)
        self.session.commit()

    def remove_line(self, order_id: uuid.UUID, line_id: uuid.UUID) -> None:
        self.session.query(PurchaseOrderLineModel).filter_by(id=line_id, purchase_order_id=order_id).delete()
        self.session.commit()

    def list(self) -> list[PurchaseOrder]:
        models = self.session.scalars(
            select(PurchaseOrderModel)
        ).all()

        return [
            purchase_order_to_domain(model)
            for model in models
        ]
