from sqlalchemy.orm import Session
from models.product import Product

class ProductRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Product).all()

    def get_by_id(self, product_id: int):
        return self.db.query(Product).filter(Product.id == product_id).first()

    def create(self, name: str, description: str, price: float):
        db_product = Product(name=name, description=description, price=price)
        self.db.add(db_product)
        self.db.commit()
        self.db.refresh(db_product)
        return db_product
