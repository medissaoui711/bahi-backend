from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ConversationCreate(BaseModel):
    device_id: UUID | None = None
    user_message: str
    language: str = "ar"


class ConversationRead(ConversationCreate):
    id: UUID
    assistant_message: str | None = None
    metadata_json: dict | None = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class RagQuery(BaseModel):
    restaurant_id: UUID
    query: str
    limit: int = 5


class RagAnswer(BaseModel):
    answer: str
    sources: list[dict]
