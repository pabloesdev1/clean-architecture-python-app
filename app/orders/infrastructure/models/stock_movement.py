import uuid
from datetime import datetime
from sqlalchemy import ForeignKey, DateTime, Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from app.orders.infrastructure.models.common import AbstractModel
from app.orders.domain.models.stock_movement import StockMovementType


class StockMovement(AbstractModel):
    __tablename__ = "stock_movements"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    product_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("products.id"), nullable=False)
    quantity: Mapped[int] = mapped_column(nullable=False)
    movement_type: Mapped[StockMovementType] = mapped_column(
        SAEnum(StockMovementType), nullable=False, default=StockMovementType.RESTOCK
    )
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    product = relationship("Product", lazy="joined")
