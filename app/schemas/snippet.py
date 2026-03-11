from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.models.code_snippet import SnippetDifficulty, SnippetSourceType, SnippetStatus


class SnippetResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    language: str
    difficulty: SnippetDifficulty
    content: str
    source_type: SnippetSourceType
    status: SnippetStatus
    created_at: datetime


class SnippetListResponse(BaseModel):
    items: list[SnippetResponse]
