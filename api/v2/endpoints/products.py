from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from core.database import get_db
from services.product_service import ProductService
from domain.product import Product, ProductCreate
from typing import List

router = APIRouter()

@router.get("/", 
    response_model=List[Product],
    summary="Get all products",
    description="Retrieve a list of all products available in the database.",
    response_description="A list of products"
)
def read_products(db: Session = Depends(get_db)):
    """
    Get all products:
    
    - **db**: Database session
    """
    service = ProductService(db)
    return service.list_products()

@router.post("/", 
    response_model=Product,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new product",
    description="Create a new product with the provided data.",
    responses={
        201: {"description": "Product created successfully"},
        400: {"description": "Invalid data provided"}
    }
)
def create_product(product_in: ProductCreate, db: Session = Depends(get_db)):
    """
    Create a new product:
    
    - **name**: Name of the product
    - **description**: Detailed description
    - **price**: Product price
    """
    service = ProductService(db)
    return service.create_product(product_in)
