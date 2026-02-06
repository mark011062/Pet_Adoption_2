# app/db.py
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Load variables from .env if present
load_dotenv()



# Base pieces for building the DB URL
DB_USER = os.getenv("DB_USER", "pet_user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "password")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5433")  # 5433 on host so it does not clash with local 5432
DB_NAME = os.getenv("DB_NAME", "pet_adoption")

# Allow a full DATABASE_URL override, otherwise build one from the pieces above
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}",
)

# Create the SQLAlchemy engine and session factory
engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for ORM models
Base = declarative_base()

print("DATABASE_URL =", DATABASE_URL)

def get_db():
    """FastAPI dependency: yield a database session and close it when done."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
