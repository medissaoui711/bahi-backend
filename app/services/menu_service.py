from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.menu import MenuItem
from app.schemas.menu import MenuItemCreate, MenuItemUpdate
from app.services.embedding_service import build_menu_embedding


async def create_menu_item(db: AsyncSession, payload: MenuItemCreate) -> MenuItem:
    data = payload.model_dump()
    data["embedding"] = await build_menu_embedding(data["name"], data.get("description"))
    item = MenuItem(**data)
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item


async def list_menu_items(db: AsyncSession, restaurant_id: UUID | None = None) -> list[MenuItem]:
    query = select(MenuItem).order_by(MenuItem.created_at.desc())
    if restaurant_id is not None:
        query = query.where(MenuItem.restaurant_id == restaurant_id)

    result = await db.execute(query)
    return list(result.scalars().all())


async def update_menu_item(db: AsyncSession, menu_item_id: UUID, payload: MenuItemUpdate) -> MenuItem | None:
    item = await db.get(MenuItem, menu_item_id)
    if item is None:
        return None

    updates = payload.model_dump(exclude_unset=True)
    for field, value in updates.items():
        setattr(item, field, value)

    if {"name", "description"} & updates.keys():
        item.embedding = await build_menu_embedding(item.name, item.description)

    await db.commit()
    await db.refresh(item)
    return item
