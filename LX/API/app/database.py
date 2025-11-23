"""
Database Configuration - Engine, Session and Base.

This file sets up the asynchronous database engine, sessionmaker, and the base class
for all models using SQLAlchemy.

!!! DO NOT MODIFY THIS FILE !!!
"""

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

# Connection string for the SQLite database using async driver
DATABASE_URL = "sqlite+aiosqlite:///ships.db"

# Create asynchronous engine
engine = create_async_engine(DATABASE_URL, echo=False)

# Create session factory
async_session = async_sessionmaker(engine, expire_on_commit=False)


# Declarative base class for models
class Base(DeclarativeBase):
    pass


# Dependency for FastAPI to provide database session in routes
async def get_session():
    async with async_session() as session:
        yield session


# >>> WARNING: DO NOT TOUCH THIS FILE
