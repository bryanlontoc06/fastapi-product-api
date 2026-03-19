from pydantic import BaseModel


# This is a Pydantic model that represents a product. It has the following fields:
# - id: an integer that represents the unique identifier of the product
# - name: a string that represents the name of the product
# - description: a string that represents the description of the product
# - price: a float that represents the price of the product
# - quantity: an integer that represents the quantity of the product in stock
class Product(BaseModel):
  id: int
  name: str
  description: str
  price: float
  quantity: int