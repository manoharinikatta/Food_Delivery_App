from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os

# MySQL credentials (read host from env so docker service name works)
DB_USER = os.getenv("DB_USER", "fooduser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "foodpass")
# Default to the docker-compose service name for the MySQL container
DB_HOST = os.getenv("DB_HOST", "food_mysql")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME", "food_delivery")

SQLALCHEMY_DATABASE_URL = (
    "mysql+pymysql://fooduser:foodpass@food_mysql:3306/food_delivery"
)


engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()
