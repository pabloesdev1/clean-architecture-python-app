import uuid
from unittest import TestCase
from app.orders.domain.models.product import Product
from tests.orders.fakes.fake_product_repository import FakeProductRepository


class TestFakeProductRepository(TestCase):

    def setUp(self) -> None:
        self.repo = FakeProductRepository()
        self.product_id = uuid.uuid4()
        self.product = Product(
            id=self.product_id,
            name="Pescado",
            price=12.50,
            description="Fresco",
            category="Mariscos",
            reorder_level=5,
            available_quantity=10,
            reserved_quantity=0,
        )

    def test_save_and_get_by_id_returns_stored_product(self):
        self.repo.save(self.product)
        retrieved = self.repo.get_by_id(self.product_id)
        self.assertIsNotNone(retrieved)
        self.assertEqual(retrieved.name, "Pescado")
        self.assertEqual(retrieved.price, 12.50)

    def test_get_by_id_returns_none_when_id_does_not_exist(self):
        random_id = uuid.uuid4()
        retrieved = self.repo.get_by_id(random_id)
        self.assertIsNone(retrieved)

    def test_list_returns_all_saved_products(self):
        self.repo.save(self.product)
        products = self.repo.list()

        self.assertIsNotNone(products)
        self.assertEqual(len(products), 1)
        self.assertEqual(products[0].id, self.product_id)
