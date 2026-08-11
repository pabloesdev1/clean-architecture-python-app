import uuid
from abc import ABC, abstractmethod
from app.orders.domain.models.product import Product


class ProductRepository(ABC):
    
    @abstractmethod
    def get_by_id(self, product_id: uuid.UUID) -> Product | None: ...

    @abstractmethod
    def list(self) -> list[Product] | None: ...