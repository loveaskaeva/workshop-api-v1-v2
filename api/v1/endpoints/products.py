from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.database import get_db
from services.product_service import ProductService
from domain.product import Product, ProductCreate
from typing import List

router = APIRouter()

@router.get("/", response_model=List[Product])
def read_products(db: Session = Depends(get_db)):
    service = ProductService(db)
    return service.list_products()

@router.post("/", response_model=Product)
def create_product(product_in: ProductCreate, db: Session = Depends(get_db)):
    service = ProductService(db)
    return service.create_product(product_in)
