
from fastapi import Depends, FastAPI
from config.database_config import get_db
from sqlalchemy.orm import Session
from models.models import Product
from dtos.orm import Product as ProductORM
import config.database_config
from config.database_config import engine

app = FastAPI()

config.database_config.Base.metadata.create_all(bind=engine)

products = [
    Product(id=1, name="Phone",
            description="iphone 16", price=10.99, quantity=10),
    Product(id=2, name="shirt",
            description="size 40 white shirt", price=19.99, quantity=5),
]


@app.get("/products")
def getProducts(db: Session = Depends(get_db)):
    db_products = db.query(ProductORM).all()
    return db_products


@app.get("/products/{id}")
def getProductById(id: int, db: Session = Depends(get_db)):
    for product in products:
        if product.id == id:
            return product
    return {"message": "Product not found"}


@app.post("/product")
def createProduct(product: Product, db: Session = Depends(get_db)):
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


@app.put("/product/{id}")
def updateProduct(id: int, updated_product: Product, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == id).first()
    if not product:
        return {"message": "Product not found"}
    for key, value in updated_product.dict().items():
        setattr(product, key, value)
    db.commit()
    db.refresh(product)
    return product


@app.delete("/product/{id}")
def deleteProduct(id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == id).first()
    if not product:
        return {"message": "Product not found"}
    db.delete(product)
    db.commit()
    return {"message": "Product deleted"}
