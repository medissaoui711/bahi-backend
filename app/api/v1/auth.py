from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.schemas.user import Token, UserCreate, UserRead
from app.services import auth_service

router = APIRouter()


@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def register(payload: UserCreate, db: AsyncSession = Depends(get_db)):
    return await auth_service.create_user(db, payload)


@router.post("/token", response_model=Token)
async def login(payload: UserCreate, db: AsyncSession = Depends(get_db)):
    return await auth_service.authenticate_user(db, payload.email, payload.password)
