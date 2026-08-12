import uuid
from unittest import TestCase
from unittest.mock import MagicMock
from app.orders.domain.models.user import User
from app.orders.application.uses_cases.approve_purchase_order_user_case import ApprovePurchaseOrderUseCase, ApprovePurchaseOrderInput
from tests.orders.fakes.fake_purchase_order_repository import FakePurchaseOrderRepository


class TestApprovePurchaseOrderUseCase(TestCase):

    def setUp(self) -> None:
        self.repository = FakePurchaseOrderRepository()
        self.use_case = ApprovePurchaseOrderUseCase(repository=self.repository)
        self.current_user = MagicMock(spec=User)

    def test_approve_purchase_order_successfully(self) -> None:
        order_id = uuid.uuid4()
        fake_order = MagicMock()
        fake_order.id = order_id
        fake_order.status = "PENDING"
        fake_order.updated_by = None
        
        self.repository.save(fake_order)

        input_data = ApprovePurchaseOrderInput(purchase_order_id=order_id)
        result = self.use_case.execute(data=input_data, current_user=self.current_user)

        self.assertEqual(result, order_id)
        self.assertEqual(fake_order.status, "APPROVED")
        self.assertEqual(fake_order.updated_by, self.current_user)
