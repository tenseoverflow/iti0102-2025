"""Data Models - ShipModel and Enums.

This file defines the data models used by SQLAlchemy to represent ships and their attributes
in the database.

!!! DO NOT MODIFY THIS FILE !!!
"""

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import JSON
from sqlalchemy import Enum as SQLEnum
from enum import Enum as PyEnum
from app.database import Base


# Enum for types of ships
class ShipType(str, PyEnum):
    LINER = "Ship of the line"
    FRIGATE = "Frigate"
    BRIG = "Brig"
    SCHOONER = "Schooner"
    GUNBOAT = "Gunboat"


# Enum for countries
class Country(str, PyEnum):
    SPAIN = "Spain"
    BRITAIN = "Britain"


# SQLAlchemy model for a ship
class ShipModel(Base):
    __tablename__ = "ships"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]  # Name of the ship
    captain: Mapped[str]  # Name of the captain
    country: Mapped[Country] = mapped_column(SQLEnum(Country))  # Country enum
    ship_type: Mapped[ShipType] = mapped_column(SQLEnum(ShipType))  # Type of ship enum
    cannons: Mapped[int]  # Number of cannons
    crew: Mapped[int]  # Number of crew members
    cargo: Mapped[dict[str, int]] = mapped_column(JSON)  # Cargo stored as JSON


# >>> WARNING: DO NOT TOUCH THIS FILE
