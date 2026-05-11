from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.device import Device
from app.schemas.device import DeviceCreate, DeviceUpdate


async def create_device(db: AsyncSession, payload: DeviceCreate) -> Device:
    device = Device(**payload.model_dump())
    db.add(device)
    await db.commit()
    await db.refresh(device)
    return device


async def list_devices(db: AsyncSession) -> list[Device]:
    result = await db.execute(select(Device).order_by(Device.created_at.desc()))
    return list(result.scalars().all())


async def update_device(db: AsyncSession, device_id: UUID, payload: DeviceUpdate) -> Device | None:
    device = await db.get(Device, device_id)
    if device is None:
        return None

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(device, field, value)

    await db.commit()
    await db.refresh(device)
    return device
