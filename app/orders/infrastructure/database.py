from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from app.orders.infrastructure.base import Base
from app.orders.infrastructure.models import Product, PurchaseOrder, PurchaseOrderLine, StockMovement
from app.settings import POSTGRES_USER, POSTGRES_HOST, POSTGRES_PORT, POSTGRES_DB, POSTGRES_PASSWORD

engine = create_engine(f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}")

SessionLocal = sessionmaker(bind=engine)

# def create_tables() -> None:
#     Base.metadata.create_all(engine)