from app.orders.domain.exceptions.base import DomainException


class InvalidProductDataError(DomainException):
    """Datos inválidos al crear o modificar un producto (nombre vacío, precio negativo, etc)."""
    pass


class InsufficientStockError(DomainException):
    """No hay suficiente stock disponible para la operación solicitada."""
    pass
