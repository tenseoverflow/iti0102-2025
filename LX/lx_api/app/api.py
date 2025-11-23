"""
API Endpoints for managing ships in the naval fleet database.

This file defines all routes related to ship operations such as:
- retrieving ships
- filtering by various criteria
- creating, updating, and deleting ships
- querying captains who own a complete fleet
"""

from typing import Dict

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy import delete, func, insert, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.models import Country, ShipModel, ShipType

router = APIRouter()


@router.get("/ships")
async def get_ships(session: AsyncSession = Depends(get_session)):
    """
    Retrieve all ships from the database.

    :param session: Async database session.
    :return: List of all ships.
    """
    result = await session.execute(select(ShipModel))
    return result.scalars().all()


@router.get("/ships/by-country/{country}")
async def get_ships_by_country(
    country: str, session: AsyncSession = Depends(get_session)
):
    """
    Retrieve all ships that belong to the specified country.

    :param country: Country name to filter ships.
    :param session: Async database session.
    :return: List of ships from the given country.
    """
    ships = await session.execute(
        select(ShipModel).where(func.lower(ShipModel.country) == country.lower())
    )

    return ships.scalars().all()


@router.get("/ships/cannons/gt/{min_cannons}")
async def get_ships_with_min_cannons(
    min_cannons: int, session: AsyncSession = Depends(get_session)
):
    """
    Retrieve all ships with more than the specified number of cannons.

    :param min_cannons: Minimum number of cannons required.
    :param session: Async database session.
    :return: List of ships with cannons greater than min_cannons.
    """
    ships = await session.execute(
        select(ShipModel).where(ShipModel.cannons >= min_cannons)
    )

    return ships.scalars().all()


@router.get("/ships/with-cargo/{item}")
async def get_ships_with_cargo(item: str, session: AsyncSession = Depends(get_session)):
    """
    Retrieve all ships that carry the specified cargo item.

    :param item: Name of the cargo item to search for.
    :param session: Async database session.
    :return: List of ships containing the cargo item.
    """
    ships = await session.execute(select(ShipModel).where(ShipModel.cargo[item]))

    return ships.scalars().all()


class ShipIn(BaseModel):
    """
    Pydantic schema for incoming ship data used in creation and update.
    """

    title: str
    captain: str
    country: Country
    ship_type: ShipType
    cannons: int
    crew: int
    cargo: Dict[str, int]


@router.post("/ships")
async def create_ship(ship: ShipIn, session: AsyncSession = Depends(get_session)):
    """
    Create a new ship with the provided information.

    :param ship: ShipIn object with ship details.
    :param session: Async database session.
    :return: Confirmation message and new ship ID.
    """
    await session.execute(insert(ShipModel).values(ship.model_dump()))

    await session.commit()


@router.put("/ships/{ship_id}")
async def update_ship(
    ship_id: int, ship: ShipIn, session: AsyncSession = Depends(get_session)
):
    """
    Fully update an existing ship by ID.

    :param ship_id: ID of the ship to update.
    :param ship: Updated ship data.
    :param session: Async database session.
    :return: Confirmation message or error.
    """
    # validated_ship = ship.model_validate()

    await session.execute(
        update(ShipModel).where(ShipModel.id == ship_id).values(ship.model_dump())
    )

    await session.commit()


@router.patch("/ships/{ship_id}/cargo")
async def update_cargo(
    ship_id: int,
    cargo_update: Dict[str, int],
    session: AsyncSession = Depends(get_session),
):
    """
    Partially update the cargo of a specific ship.

    :param ship_id: ID of the ship.
    :param cargo_update: Dictionary with cargo updates.
    :param session: Async database session.
    :return: Confirmation and updated cargo.
    """
    result = await session.execute(
        select(ShipModel.cargo).where(ShipModel.id == ship_id)
    )
    cargo = result.scalar_one()

    cargo.update(cargo_update)

    await session.execute(
        update(ShipModel).where(ShipModel.id == ship_id).values(cargo=cargo)
    )

    await session.commit()


@router.delete("/ships/{ship_id}")
async def delete_ship(ship_id: int, session: AsyncSession = Depends(get_session)):
    """
    Delete a ship by its ID.

    :param ship_id: ID of the ship to delete.
    :param session: Async database session.
    :return: Confirmation or error message.
    """
    await session.execute(delete(ShipModel).where(ShipModel.id == ship_id))

    await session.commit()


@router.get("/captains/with-fleet")
async def captains_with_full_fleet(session: AsyncSession = Depends(get_session)):
    """
    Get captains who own at least one ship of each available ship type.

    A "fleet" is defined as having one or more ships of each ShipType enum.

    :param session: Async database session.
    :return: List of qualified captains.
    """
    # result = await session.execute(
    #     select(ShipModel.captain).where(
    #         ShipModel.ship_type == ShipType.LINER
    #         and ShipModel.ship_type == ShipType.FRIGATE
    #         and ShipModel.ship_type == ShipType.BRIG
    #         and ShipModel.ship_type == ShipType.SCHOONER
    #         and ShipModel.ship_type == ShipType.GUNBOAT
    #     )
    # )

    result = await session.execute(
        select(ShipModel.captain)
        .having(func.count(ShipModel.ship_type) == len(ShipType))
        .group_by(ShipModel.captain)
    )

    return result.scalars().all()
