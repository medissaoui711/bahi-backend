from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class RestaurantBase(BaseModel):
    name: str
    description: str | None = None
    address: str | None = None
    phone: str | None = None


class RestaurantCreate(RestaurantBase):
    pass


class RestaurantUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    address: str | None = None
    phone: str | None = None


class RestaurantRead(RestaurantBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
