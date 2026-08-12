import uuid
from app.orders.domain.models.product import Product
from app.orders.domain.contracts.product_repository import ProductRepository


class FakeProductRepository(ProductRepository):

    def __init__(self) -> None:
        self._products: dict[uuid.UUID, Product] = {}

    def get_by_id(self, product_id: uuid.UUID) -> Product | None:
        return self._products.get(product_id)

    def list(self) -> list[Product] | None:
        return list(self._products.values())

    def save(self, product: Product) -> None:
        self._products[product.id] = product