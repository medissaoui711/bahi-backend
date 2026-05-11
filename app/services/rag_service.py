from sqlalchemy.ext.asyncio import AsyncSession

from app.models.conversation import Conversation
from app.schemas.conversation import ConversationCreate, RagAnswer, RagQuery
from app.services.menu_service import list_menu_items


async def answer_menu_query(db: AsyncSession, payload: RagQuery) -> RagAnswer:
    items = await list_menu_items(db, payload.restaurant_id)
    sources = [
        {
            "id": str(item.id),
            "name": item.name,
            "description": item.description,
            "price": str(item.price),
        }
        for item in items[: payload.limit]
    ]
    answer = "وجدت هذه الخيارات في القائمة." if sources else "لم أجد عناصر مطابقة في القائمة."
    return RagAnswer(answer=answer, sources=sources)


async def create_conversation(db: AsyncSession, payload: ConversationCreate) -> Conversation:
    conversation = Conversation(
        device_id=payload.device_id,
        user_message=payload.user_message,
        assistant_message="تم استلام رسالتك.",
        language=payload.language,
    )
    db.add(conversation)
    await db.commit()
    await db.refresh(conversation)
    return conversation
