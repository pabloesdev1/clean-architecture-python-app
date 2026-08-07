from fastapi import APIRouter
from app.orders.interface.api.v1.routes.orders import router as order_router
from app.orders.interface.api.v1.routes.auth import router as auth_router

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(auth_router)
api_router.include_router(order_router)