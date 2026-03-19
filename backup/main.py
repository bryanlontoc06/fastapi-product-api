from fastapi import FastAPI
from models import Product

app = FastAPI()

@app.get("/")
def greet():
    return {"message": "Hello, World!"}

products = [
    Product(id=1, name="Phone", description="Budget phone", price=999, quantity=10),
    Product(id=2, name="Laptop", description="Gaming laptop", price=1999, quantity=5),
    Product(id=3, name="Headphones", description="Noise cancelling headphones", price=299, quantity=15),
    Product(id=4, name="Smartwatch", description="Fitness smartwatch", price=199, quantity=20)
]

@app.get('/products')
def get_all_products():
    return products

@app.get('/product/{product_id}')
def get_product_by_id(product_id: int):
    for product in products:
        if product.id == product_id:
            return product
    print(f"Product not found for ID: {product_id}")
    return {"message": "Product not found"}

@app.post('/product')
def add_product(product: Product):
    products.append(product)
    return product

@app.put('/product')
def update_product(product_id: int, product: Product):
    for i in range(len(products)):
      print(f"i: {i}")
      print(f"Product: {products[i].id}")
      print(f"Product_id: {product_id}")
      if products[i].id == product_id:
        products[i] = product
        return "Product Updated Successfully"
    return {"message": "Product not found"}

@app.delete('/product/{product_id}')
def delete_product(product_id: int):
    for i in range(len(products)):
      if products[i].id == product_id:
        del products[i]
        return "Product Deleted Successfully"
    return {"message": "Product not found"}