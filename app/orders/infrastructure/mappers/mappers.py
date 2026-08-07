import uuid
from app.orders.domain.models.purchase_order import PurchaseOrder
from app.orders.domain.models.product import Product
from app.orders.domain.models.value_objects.quantity import Quantity
from app.orders.domain.models.purchase_order_line import PurchaseOrderLine
from app.orders.infrastructure.models import PurchaseOrder as PurchaseOrderModel, \
    Product as ProductModel,  PurchaseOrderLine as PurchaseOrderLineModel
from app.orders.domain.models.user import User
from app.orders.infrastructure.models.user import User as UserModel


def purchase_order_to_domain(model: PurchaseOrderModel) -> PurchaseOrder:
    return PurchaseOrder(
        supplier_id=model.supplier_id,
        purchase_order_lines=[line_to_domain(line) for line in model.lines],
        status=model.status,
        id=model.id,
        created_at=model.created_at,
        updated_at=model.updated_at,
    )

def line_to_domain(model: PurchaseOrderLineModel) -> PurchaseOrderLine:
    return PurchaseOrderLine(
        product=product_to_domain(model.product),
        quantity=Quantity(amount=model.quantity),
        unit_price=float(model.unit_price),
        id=model.id,
    )

def product_to_domain(model: ProductModel) -> Product:
    return Product(
        name=model.name,
        price=float(model.price),
        description=model.description,
        category=model.category,
        reorder_level=model.reorder_level,
        available_quantity=model.available_quantity,
        reserved_quantity=model.reserved_quantity,
        id=model.id,
    )

def purchase_order_to_model(order: PurchaseOrder) -> PurchaseOrderModel:
    return PurchaseOrderModel(
        id=order.id,
        supplier_id=order.supplier_id,
        status=order.status,
        created_at=order.created_at,
        updated_at=order.updated_at,
        created_by_id=order.created_by.id if order.created_by is not None else None,
        updated_by_id=order.updated_by.id if order.updated_by is not None else None,
        lines=[line_to_model(line, order.id) for line in order.purchase_order_lines],
    )


def line_to_model(line: PurchaseOrderLine, order_id: uuid.UUID) -> PurchaseOrderLineModel:
    return PurchaseOrderLineModel(
        id=line.id,
        purchase_order_id=order_id,
        product_id=line.product.id,
        quantity=line.quantity.amount,
        unit_price=line.unit_price,
    )

def user_to_domain(model: UserModel) -> User:
    return User(
        name=model.name,
        email=model.email,
        id=model.id,
        password_hash=model.password_hash
    )
