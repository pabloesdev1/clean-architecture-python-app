
from app.orders.domain.exceptions.base import DomainException


class PurchaseOrderNotPendingError(DomainException):
    """Se intentó modificar una orden que no está en estado PENDING."""
    pass


class EmptyPurchaseOrderError(DomainException):
    """Se intentó aprobar una orden sin líneas."""
    pass


class InvalidPurchaseOrderStatusTransitionError(DomainException):
    """Transición de estado no permitida (ej. recibir sin aprobar)."""
    pass


class InvalidPurchaseOrderLineError(DomainException):
    """Datos inválidos al crear una línea de orden de compra (precio negativo, etc)."""
    pass
