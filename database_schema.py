
from sqlalchemy import Float, Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


# Define the base class for our models
class Base(DeclarativeBase):
    pass

# Define the Product model
class Product(Base):
    # Define the name of the table in the database
    __tablename__ = "products"

    # Define the columns in the products table
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(String(500))
    price: Mapped[float] = mapped_column(Float)
    quantity: Mapped[int] = mapped_column(Integer)