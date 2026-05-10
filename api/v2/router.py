from fastapi import APIRouter
from api.v2.endpoints import products

api_router = APIRouter()
api_router.include_router(products.router, prefix="/products", tags=["products v2"])
