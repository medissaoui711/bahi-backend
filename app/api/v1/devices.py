from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.schemas.device import DeviceCreate, DeviceRead, DeviceUpdate
from app.services import device_service

router = APIRouter()


@router.post("", response_model=DeviceRead, status_code=status.HTTP_201_CREATED)
async def create_device(payload: DeviceCreate, db: AsyncSession = Depends(get_db)):
    return await device_service.create_device(db, payload)


@router.get("", response_model=list[DeviceRead])
async def list_devices(db: AsyncSession = Depends(get_db)):
    return await device_service.list_devices(db)


@router.patch("/{device_id}", response_model=DeviceRead)
async def update_device(device_id: UUID, payload: DeviceUpdate, db: AsyncSession = Depends(get_db)):
    device = await device_service.update_device(db, device_id, payload)
    if device is None:
        raise HTTPException(status_code=404, detail="Device not found")
    return device
