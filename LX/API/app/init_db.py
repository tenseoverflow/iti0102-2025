"""Database Initializer."""

import asyncio
from app.database import engine, Base, async_session
from app.models import ShipModel, Country, ShipType


async def setup_and_seed():
    """
    Drops all existing tables and recreates them.
    Then seeds the database with initial ship entries.

    !!! DO NOT MODIFY THIS FUNCTION !!!
    """

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    async with async_session() as session:
        ships = [
            ShipModel(
                title="HMS Victory",
                captain="Horatio Nelson",
                country=Country.BRITAIN,
                ship_type=ShipType.LINER,
                cannons=104,
                crew=850,
                cargo={"gunpowder": 1000, "rum": 500},
            ),
            ShipModel(
                title="HMS Surprise",
                captain="Horatio Nelson",
                country=Country.BRITAIN,
                ship_type=ShipType.FRIGATE,
                cannons=44,
                crew=280,
                cargo={"spices": 200},
            ),
            ShipModel(
                title="HMS Swift",
                captain="Horatio Nelson",
                country=Country.BRITAIN,
                ship_type=ShipType.BRIG,
                cannons=18,
                crew=120,
                cargo={"tools": 150},
            ),
            ShipModel(
                title="HMS Sparrow",
                captain="Horatio Nelson",
                country=Country.BRITAIN,
                ship_type=ShipType.SCHOONER,
                cannons=8,
                crew=50,
                cargo={"mail": 20},
            ),
            ShipModel(
                title="HMS Hornet",
                captain="Horatio Nelson",
                country=Country.BRITAIN,
                ship_type=ShipType.GUNBOAT,
                cannons=2,
                crew=20,
                cargo={"ammo": 50},
            ),
        ]

        session.add_all(ships)
        await session.commit()


if __name__ == "__main__":
    # Entry point: run this file directly to reset and populate the DB
    asyncio.run(setup_and_seed())
