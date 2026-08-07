from fastapi import Depends
from fastapi import APIRouter
from sqlalchemy.orm import Session
from app.orders.domain.models.user import User
from app.orders.application.uses_cases.list_purchase_orders_use_case import ListPurchaseOrdersUseCase, ListPurchaseOrdersOutput
from app.orders.application.uses_cases.create_purchase_order_use_case import CreatePurchaseOrderUseCase, \
    CreatePurchaseOrderInput, CreatePurchaseOrderOutput
from app.orders.application.uses_cases.add_line_to_purchase_order_use_case import AddLineToPurchaseOrderUseCase, \
    AddLineToPurchaseOrderInput
from app.orders.application.uses_cases.approve_purchase_order_user_case import ApprovePurchaseOrderUseCase, ApprovePurchaseOrderInput
from app.orders.application.uses_cases.receive_purchase_order_user_case import ReceivePurchaseOrderUseCase, ReceivePurchaseOrderInput
from app.orders.application.uses_cases.cancel_purchase_order_user_case import CancelPurchaseOrderUseCase, CancelPurchaseOrderInput
from app.orders.application.uses_cases.list_products_use_case import ListProductsUseCase, ListProductsOutput
from app.orders.infrastructure.repositories.postgres_product_repository import PostgresProductRepository
from app.orders.infrastructure.repositories.postgres_purchase_order_repository import PostgresPurchaseOrderRepository
from app.orders.interface.api.v1.dependencies import get_db, get_current_user


router = APIRouter(prefix="/orders", tags=["Orders"])


@router.get("/products")
def list_products(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user) 
) -> list[ListProductsOutput]:
    repository = PostgresProductRepository(db)
    return ListProductsUseCase(repository).execute(current_user)


@router.get("/")
def list_purchase_order(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user) 
) -> list[ListPurchaseOrdersOutput]:
    repository = PostgresPurchaseOrderRepository(db)
    return ListPurchaseOrdersUseCase(repository).execute(current_user)


@router.post("/")
def create_purchase_order(
    data: CreatePurchaseOrderInput,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user) 
) -> CreatePurchaseOrderOutput:
    repository = PostgresPurchaseOrderRepository(db)
    return CreatePurchaseOrderUseCase(repository).execute(data, current_user)


@router.post("/items/")
def add_item_to_purchase_order(
    data: AddLineToPurchaseOrderInput,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    repository = PostgresPurchaseOrderRepository(db)
    product_repository = PostgresProductRepository(db)
    return AddLineToPurchaseOrderUseCase(repository, product_repository).execute(data, current_user)


@router.patch("/receive")
def receive_purchase_order_status(
    data: ReceivePurchaseOrderInput,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    repository = PostgresPurchaseOrderRepository(db)
    return ReceivePurchaseOrderUseCase(repository).execute(data, current_user)


@router.patch("/approve")
def approve_purchase_order_status(
    data: ApprovePurchaseOrderInput,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    repository = PostgresPurchaseOrderRepository(db)
    return ApprovePurchaseOrderUseCase(repository).execute(data, current_user)


@router.patch("/cancell")
def cancell_purchase_order_status(
    data: CancelPurchaseOrderInput,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    repository = PostgresPurchaseOrderRepository(db)
    return CancelPurchaseOrderUseCase(repository).execute(data, current_user)
