from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.schemas.restaurant import RestaurantCreate, RestaurantRead, RestaurantUpdate
from app.services import restaurant_service

router = APIRouter()


@router.post("", response_model=RestaurantRead, status_code=status.HTTP_201_CREATED)
async def create_restaurant(payload: RestaurantCreate, db: AsyncSession = Depends(get_db)):
    return await restaurant_service.create_restaurant(db, payload)


@router.get("", response_model=list[RestaurantRead])
async def list_restaurants(db: AsyncSession = Depends(get_db)):
    return await restaurant_service.list_restaurants(db)


@router.get("/{restaurant_id}", response_model=RestaurantRead)
async def get_restaurant(restaurant_id: UUID, db: AsyncSession = Depends(get_db)):
    restaurant = await restaurant_service.get_restaurant(db, restaurant_id)
    if restaurant is None:
        raise HTTPException(status_code=404, detail="Restaurant not found")
    return restaurant


@router.patch("/{restaurant_id}", response_model=RestaurantRead)
async def update_restaurant(restaurant_id: UUID, payload: RestaurantUpdate, db: AsyncSession = Depends(get_db)):
    restaurant = await restaurant_service.update_restaurant(db, restaurant_id, payload)
    if restaurant is None:
        raise HTTPException(status_code=404, detail="Restaurant not found")
    return restaurant
