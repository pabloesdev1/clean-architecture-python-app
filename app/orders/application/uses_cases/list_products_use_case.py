import uuid
from pydantic import BaseModel
from app.orders.domain.models.user import User
from app.orders.domain.contracts.product_repository import ProductRepository


class ListProductsOutput(BaseModel):
    id: uuid.UUID
    name: str
    price: float
    description: str
    category: str
    reorder_level: int
    available_quantity: int


class ListProductsUseCase:

    def __init__(
        self,
        repository: ProductRepository
    ):
        self.repository = repository

    def execute(self, current_user: User) -> list[ListProductsOutput]:
        return [
            ListProductsOutput(
                id=item.id,
                name=item.name,
                description=item.description,
                price=item.price,
                category=item.category,
                reorder_level=item.reorder_level,
                available_quantity=item.available_quantity
            )
            for item in self.repository.list()
        ]
            
