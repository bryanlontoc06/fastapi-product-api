from typing import Annotated

from sqlalchemy.orm import Session

import database_schema
from config import engine, session
from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for simplicity, adjust as needed
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)

# will create the tables in the database if they don't exist
database_schema.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return {"message": "Hello, World!"}

products = [
    Product(id=1, name="Phone", description="Budget phone", price=999, quantity=10),
    Product(id=2, name="Laptop", description="Gaming laptop", price=1999, quantity=5),
    Product(id=3, name="Headphones", description="Noise cancelling headphones", price=299, quantity=15),
    Product(id=4, name="Smartwatch", description="Fitness smartwatch", price=199, quantity=20)
]

# ============================================================

# Dependency to get a database session for each request. This ensures that the database connection is properly managed and closed after the request is processed.
def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

# ============================================================

# Initialize the database with the products
# This function will be called when the application starts to populate the database with the initial products.
# Note: In a real application, you might want to handle this differently, such as using a migration tool or seeding the database separately.
def init_db():
    db = session()
    # Check if the products already exist in the database to avoid duplicates
    count = db.query(database_schema.Product).count()
    if count == 0:
        for product in products:
            db.add(database_schema.Product(**product.model_dump()))
        db.commit()

init_db()

# ============================================================

@app.get('/products')
def get_all_products(db: Annotated[Session, Depends(get_db)]):
    db_products = db.query(database_schema.Product).all()
    return db_products

@app.get('/product/{product_id}')
def get_product_by_id(product_id: int, db: Annotated[Session, Depends(get_db)]):
    db_product = db.query(database_schema.Product).filter(database_schema.Product.id == product_id).first()
    if db_product:
        return db_product
    print(f"Product not found for ID: {product_id}")
    return {"message": "Product not found"}

@app.post('/products')
def add_product(product: Product, db: Annotated[Session, Depends(get_db)]):
    new_product = database_schema.Product(**product.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

@app.put('/products/{product_id}')
def update_product(product_id: int, product: Product, db: Annotated[Session, Depends(get_db)]):
    db_product = db.query(database_schema.Product).filter(database_schema.Product.id == product_id).first()

    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        db.refresh(db_product)
        return db_product
    else:
        return {"message": "Product not found"}

@app.delete('/products/{product_id}')
def delete_product(product_id: int, db: Annotated[Session, Depends(get_db)]):
    db_product = db.query(database_schema.Product).filter(database_schema.Product.id == product_id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return { "message": "Product deleted successfully" }
    else:
        return {"message": "Product not found"}