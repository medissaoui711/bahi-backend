from fastapi import APIRouter

from app.api.v1 import auth, conversations, devices, menus, rag, restaurants

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(restaurants.router, prefix="/restaurants", tags=["restaurants"])
api_router.include_router(devices.router, prefix="/devices", tags=["devices"])
api_router.include_router(menus.router, prefix="/menus", tags=["menus"])
api_router.include_router(rag.router, prefix="/rag", tags=["rag"])
api_router.include_router(conversations.router, prefix="/conversations", tags=["conversations"])
