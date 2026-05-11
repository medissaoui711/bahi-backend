from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.restaurant import Restaurant
from app.schemas.restaurant import RestaurantCreate, RestaurantUpdate


async def create_restaurant(db: AsyncSession, payload: RestaurantCreate) -> Restaurant:
    restaurant = Restaurant(**payload.model_dump())
    db.add(restaurant)
    await db.commit()
    await db.refresh(restaurant)
    return restaurant


async def list_restaurants(db: AsyncSession) -> list[Restaurant]:
    result = await db.execute(select(Restaurant).order_by(Restaurant.created_at.desc()))
    return list(result.scalars().all())


async def get_restaurant(db: AsyncSession, restaurant_id: UUID) -> Restaurant | None:
    return await db.get(Restaurant, restaurant_id)


async def update_restaurant(db: AsyncSession, restaurant_id: UUID, payload: RestaurantUpdate) -> Restaurant | None:
    restaurant = await get_restaurant(db, restaurant_id)
    if restaurant is None:
        return None

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(restaurant, field, value)

    await db.commit()
    await db.refresh(restaurant)
    return restaurant
