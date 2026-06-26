from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# ❌ safety check (VERY important)
if not DATABASE_URL:
    raise ValueError("DATABASE_URL is not set in .env file")


# If you're using SQLite, add special config
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False}
    )
else:
    # PostgreSQL / MySQL / production DB
    engine = create_engine(
        DATABASE_URL,
        pool_pre_ping=True,   # checks stale connections
        pool_recycle=300
    )


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


# ✅ CLEAN FASTAPI DEPENDENCY (IMPORTANT)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()