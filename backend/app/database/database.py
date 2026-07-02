from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.utils.config import DATABASE_URL
from app.database.base import Base

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()