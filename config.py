from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "mysql+pymysql://fastapi:admin@localhost:3306/fastapi_db"
engine = create_engine(
  db_url,
  echo=True,  # optional: prints SQL queries in console
  future=True  # recommended for SQLAlchemy 2.0
)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
