from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.schemas.menu import MenuItemCreate, MenuItemRead, MenuItemUpdate
from app.services import menu_service

router = APIRouter()


@router.post("", response_model=MenuItemRead, status_code=status.HTTP_201_CREATED)
async def create_menu_item(payload: MenuItemCreate, db: AsyncSession = Depends(get_db)):
    return await menu_service.create_menu_item(db, payload)


@router.get("", response_model=list[MenuItemRead])
async def list_menu_items(restaurant_id: UUID | None = Query(default=None), db: AsyncSession = Depends(get_db)):
    return await menu_service.list_menu_items(db, restaurant_id)


@router.patch("/{menu_item_id}", response_model=MenuItemRead)
async def update_menu_item(menu_item_id: UUID, payload: MenuItemUpdate, db: AsyncSession = Depends(get_db)):
    item = await menu_service.update_menu_item(db, menu_item_id, payload)
    if item is None:
        raise HTTPException(status_code=404, detail="Menu item not found")
    return item
