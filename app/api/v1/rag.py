from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.schemas.conversation import RagAnswer, RagQuery
from app.services import rag_service

router = APIRouter()


@router.post("/query", response_model=RagAnswer)
async def query_menu(payload: RagQuery, db: AsyncSession = Depends(get_db)):
    return await rag_service.answer_menu_query(db, payload)
