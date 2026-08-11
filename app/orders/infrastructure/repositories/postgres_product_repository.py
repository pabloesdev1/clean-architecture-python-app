import uuid
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.orders.domain.contracts.product_repository import ProductRepository
from app.orders.domain.models.product import Product
from app.orders.infrastructure.models.product import Product as ProductModel
from app.orders.infrastructure.mappers.mappers import product_to_domain


class PostgresProductRepository(ProductRepository):

    def __init__(self, session: Session) -> None:
        self.session = session

    def get_by_id(self, product_id: uuid.UUID) -> Product | None:
        model = self.session.get(ProductModel, product_id)
        if model is None:
            return None
        return product_to_domain(model)

    def list(self):
        stmt = select(ProductModel)
        models = self.session.scalars(stmt).all()
        return [product_to_domain(model) for model in models]
