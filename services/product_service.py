from sqlalchemy.orm import Session
from repositories.product_repository import ProductRepository
from domain.product import ProductCreate

class ProductService:
    def __init__(self, db: Session):
        self.repository = ProductRepository(db)

    def list_products(self):
        return self.repository.get_all()

    def create_product(self, product_in: ProductCreate):
        return self.repository.create(
            name=product_in.name,
            description=product_in.description,
            price=product_in.price
        )
